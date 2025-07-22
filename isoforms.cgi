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
template = env.get_template('display.html')

# Define UniProtKB APIs using its URL
UNIPROT_API = "https://rest.uniprot.org/uniprotkb/"

# Function to retrieve isoforms from UniprotKB
def fetch_isoforms(protein):
    response = requests.get(f"{UNIPROT_API}{protein}.json")

    # Error handeling
    if response.status_code != 200:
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

                # Store only if an isoformId exists
                if isoform_id:
                    isoforms.append({"id": isoform_id[0], "value": f"Isoform {isoform_name} of {protein_name}"})

    return isoforms if isoforms else None                    

    # Debugging statements... to view full JSON response
    #print("<h2>Full UniProtKB Response:</h2>")
    #print("<pre>")
    #print(json.dumps(data, indent=4))  # Print everything in JSON format
    #print("</pre>")

    # Debugging statements... to view extracted isoforms to confirm storage
    #print("<h2>Extracted Isoforms:</h2>")
    #print("<pre>")
    #print(json.dumps(isoforms, indent=4))  # Print structured isoform list
    #print("</pre>")

def main():
    print("Content-Type: text/html\n\n")

    # Parse get request query parameters manually
    query_string = os.environ.get("QUERY_STRING", "")
    params = urllib.parse.parse_qs(query_string)

    # Extract protein accession
    protein = params.get("protein", [""])[0]  

    # Error handeling   
    if not protein:
        print("<h2>Error: No protein accession provided.</h2>")
        return

    # Get list of isoforms for the given protein accession
    isoform_list = fetch_isoforms(protein)

     Debugging isoform list
    if isoform_list is None:
        print("<h2>Debug: No isoforms found.</h2>")
    else:
        print("<h2>Debug: Extracted Isoforms</h2>")
        print("<pre>")
        print(json.dumps(isoform_list, indent=4))  # Prints list of extracted isoforms
        print("</pre>")

    # Render the HTML template with the results
    if isoform_list is None:
        print(template.render(protein=protein, isoforms=[], error="No isoforms found."))
    else:
        print(template.render(protein=protein, isoforms=isoform_list, error=None))

if __name__ == "__main__":
    main()