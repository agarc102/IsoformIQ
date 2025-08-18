// Prevents page refresh
console.log("isoform_list element:", document.getElementById("isoform_list"));
document.getElementById("protein_search").addEventListener("submit", function(event) {
        event.preventDefault();
});

// Prevents full page reload
document.getElementById("search").addEventListener("click", async function(event) {
    event.preventDefault();

    let proteinAccession = document.getElementById("protein").value.trim();
    if (!proteinAccession) {
        alert("Please enter a valid protein accession number.");
        return;
    }

    let url = `./isoforms.cgi?protein=${proteinAccession}&format=json`;
    console.log("Fetching URL:", url);

    try {
        let response = await fetch(url, { cache: "no-store" });
        console.log("Response status:", response.status);
        console.log("Response ok:", response.ok);

        let text = await response.text();
        console.log("Raw response:", text);

        let data = JSON.parse(text);
        console.log("Parsed JSON:", data);

        let isoforms = data.isoforms || [];

        // Continue with isoform rendering
        if (isoforms.length === 0) {
            document.getElementById("isoform_list").innerHTML = `<p>No isoforms found for ${proteinAccession}.</p>`;
            return;
            }

        let html = "<h3>Select two isoforms to compare:</h3><form id='compare-form'>";
        isoforms.forEach((isoform) => {
            html += `<input type='checkbox' name='isoform' value='${isoform.id}'> ${isoform.id} - ${isoform.value}<br>`;
        });

        html += "<button type='button' id='compare-button'>Compare</button></form>";
        document.getElementById("isoform_list").innerHTML = html;

        document.getElementById("compare-button").addEventListener("click", function() {
            let selected = document.querySelectorAll("input[name='isoform']:checked");
            if (selected.length !== 2) {
                alert("Please select exactly two isoforms.");
                return;
            }
            let isoform1 = selected[0].value;
            let isoform2 = selected[1].value;
            window.location.href = `comparison.cgi?isoform1=${isoform1}&isoform2=${isoform2}`;
        });

    } catch (error) {
        console.error("Fetch error:", error);
        document.getElementById("isoform_list").innerHTML = `<p>Failed to retrieve data.</p>`;
    }
});
