#!/usr/bin/env python3

import cgi, json
import requests
import jinja2
import os
import urllib.parse

# Set up Jinja2 template loader
# Tell the template loader where to search for template files
templateLoader = jinja2.FileSystemLoader( searchpath="./templates" )

# Create environment and load the template
env = jinja2.Environment(loader=templateLoader, extensions=['jinja2.ext.loopcontrols'])
template = env.get_template('compare.html')

# Define UniProtKB APIs using its URL
UNIPROT_API = "https://rest.uniprot.org/uniprotkb/"

# Retrieve isoform data from UniprotKB
def fetch_isoform_data(isoform):
    response = requests.get(f"{UNIPROT_API}{isoform}.json")

    # Error handeling
    if response.status_code != 200:
        return {} 

    # Convert API response to JSON format
    try:
        data = response.json()
    except json.JSONDecodeError:
        print(f"<h2>Error: Invalid JSON response for {isoform}.</h2>")
        return {}

    # Extract isoform data from UniProtKB JSON response
    return {
        "name": data.get("proteinDescription", {}).get("recommendedName", {}).get("fullName", {}).get("value", "No name found"),
        "sequence": data.get("sequence", {}).get("value", "No sequence available"),  # Ensure correct key usage
        "length": data.get("sequence", {}).get("length", "Unknown length"),
        "function": next((comment.get("text", "No functional description available") for comment in data.get("comments", []) if comment.get("commentType") == "FUNCTION"), "No functional description available")
    }

def main():
    print("Content-Type: text/html\n\n")

    # Parse get request query parameters manually
    query_string = os.environ.get("QUERY_STRING", "")
    params = urllib.parse.parse_qs(query_string)

    # Extract isoform IDs
    isoform1 = params.get("isoform1", [""])[0]
    isoform2 = params.get("isoform2", [""])[0]

    # Get data for both isoforms
    data1 = fetch_isoform_data(isoform1) or {}
    data2 = fetch_isoform_data(isoform2) or {}

    if not isoform1 or not isoform2:
        print("<p2>Error: Missing isoform IDs.</p2>")
        return

    # Debugging statements... to view extracted isoforms and fetched data
    print("<p2>Debugging Data:</p2>")
    print("<pre>")
    print(f"Selected Isoforms: {isoform1}, {isoform2}")
    print(json.dumps({"isoform1": data1, "isoform2": data2}, indent=4))
    print("</pre>")

    # Debugging statements... to view errors in template render
    #try:
    #    html_output = template.render(isoform1=isoform1, isoform2=isoform2, data1=data1, data2=data2)
    #    print(html_output)  # Ensure the page correctly displays the comparison
    #except Exception as e:
    #    print(f"<p2>Error Rendering Template: {e}</p2>")  # Debug template issues

    print(template.render(isoform1=isoform1, isoform2=isoform2, data1=data1, data2=data2))

if __name__ == "__main__":
    main()