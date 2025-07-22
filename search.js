// Function to execute search via an AJAX call
$(document).ready(function() {
    $("#protein").autocomplete({
        source: function(request, response) {
            $.ajax({
                url: `https://rest.uniprot.org/uniprotkb/search?query=${request.term}&fields=accession&size=50`, // Fetch more results for filtering
                dataType: "json",
                success: function(data) {
                    if (!data.results) return;

                    // Ensure results start with the user's input
                    let proteinSuggestions = data.results
                        .map(item => item.primaryAccession)
                        .filter(accession => accession.startsWith(request.term));
                    // Send filtered results to autocomplete dropdown
                    response(proteinSuggestions);  
                },
                error: function(jqXHR, textStatus, errorThrown) {
                    console.error("Autocomplete AJAX Error:", textStatus, errorThrown);
                }
            });
        },
        // Start autocomplete dropdown after typing at least 2 characters
        minLength: 2  
    });
});

// Prevents page refresh
document.getElementById("protein_search").addEventListener("submit", function(event) {
    event.preventDefault();
});

// Prevents full page reload
document.getElementById("search").addEventListener("click", async function(event) {
    event.preventDefault();

    // Search button functionality
    let proteinAccession = document.getElementById("protein").value.trim();

    if (!proteinAccession) {
        alert("Please enter a valid protein accession number.");
        return;
    }

    try {
        let response = await fetch(`./isoforms.cgi?protein=${proteinAccession}`);
        let data = await response.json();
        console.log("Debug: Received JSON response:", data);

        let isoforms = data.isoforms || [];  // Ensure isoforms exist

        if (isoforms.length === 0) {
            document.getElementById("isoform-list").innerHTML = `<p>No isoforms found for ${proteinAccession}.</p>`;
            return;
        }

        // Generate list with checkboxes for selection
        let html = "<h3>Select two isoforms to compare:</h3><form id='compare-form'>";
        isoforms.forEach((isoform) => {
            html += `<input type='checkbox' name='isoform' value='${isoform.id}'> ${isoform.id} - ${isoform.name}<br>`;
        });
        html += "<button type='button' id='compare-button'>Compare</button></form>";
        document.getElementById("isoform-list").innerHTML = html;

        // Redirect compare button to comparison.cgi
        document.getElementById("compare-button").addEventListener("click", function() {
            let selected = document.querySelectorAll("input[name='isoform']:checked");

            if (selected.length !== 2) {
                alert("Please select exactly two isoforms.");
                return;
            }

            let isoform1 = selected[0].value;
            let isoform2 = selected[1].value;

            // Redirect to comparison.cgi with selected isoforms
            window.location.href = `comparison.cgi?isoform1=${isoform1}&isoform2=${isoform2}`;
        });

    // Error handeling    
    } catch (error) {
        console.error("Error fetching data:", error);
        document.getElementById("isoform-list").innerHTML = `<p>Failed to retrieve data.</p>`;
    }
});