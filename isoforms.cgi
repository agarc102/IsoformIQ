#!/usr/bin/env python3

import requests, json, sys
import jinja2
import os
import urllib.parse

# Set up Jinja2 template loader
templateLoader = jinja2.FileSystemLoader(searchpath="./templates")
env = jinja2.Environment(loader=templateLoader, extensions=['jinja2.ext.loopcontrols'])
template = env.get_template('display.html')

# Function to retrieve isoforms from UniProtKB
def fetch_isoforms(protein):

    params = {"fields": "accession,protein_name,cc_alternative_products"}
    headers = {"accept": "application/json"}
    base_url = f"https://rest.uniprot.org/uniprotkb/{protein}"

    #response = requests.get(base_url, headers=headers, params=params)

    #if not response.ok:
    #    print(f"<h2>Error fetching data: {response.status_code} - {response.reason}</h2>")
    #   return None

    try:
        response = requests.get(base_url, params=params)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return None

    # Convert API response to JSON format
    data = response.json()

    # Initialize an empty list to store isoform data
    isoforms = []

   # Retreive isofrom data from UniProtKB and store in append to isoforms list
    for product in data.get("comments", []):
            if product.get("commentType") == "ALTERNATIVE PRODUCTS":
                for isoform in product.get("isoforms", []):
                    isoform_id = isoform.get("isoformIds", [])
                    isoform_name = isoform.get("name", {}).get("value", "Unnamed Isoform")
                    protein_name = data.get("proteinDescription", {}).get("recommendedName", {}).get("fullName", {}).get("value", "Unknown Protein")
                    #print(f"Debug: Isoform ID = {isoform_id}")

                    if isoform_id:
                        isoforms.append({
                            "id": isoform_id[0],
                            "value": f"Isoform {isoform_name} of {protein_name}"})

    return isoforms if isoforms else None

# Main CGI handler
def main():

    # Parse GET request query parameters
    query_string = os.environ.get("QUERY_STRING", "")
    params = urllib.parse.parse_qs(query_string)

    print(f"<p>Test #9</p>")

    # Extract protein accession
    protein = params.get("protein", [""])[0]
    format_type = params.get("format", ["html"])[0]  # default to HTML


    if not protein:
        print("Cache-Control: no-store") #reinforce no-cache behavior
        print("Content-Type: text/html\n")
        print("<h2>Error: No protein accession provided.</h2>")
        return

    # Get list of isoforms for the given protein accession
    isoform_list = fetch_isoforms(protein)

    if format_type == "json":
        print("Cache-Control: no-store")
        print("Content-Type: application/json\n")
        print(json.dumps({"protein": protein, "isoforms": isoform_list or []}))
        return

    #Render the HTML template with the results
    if isoform_list is None:
        print(template.render(protein=protein, isoforms=[], error="No isoforms found."))
    else:
        print(template.render(protein=protein, isoforms=isoform_list, error=None))

if __name__ == "__main__":
    main()
