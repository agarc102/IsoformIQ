* **ABOUT**

IsoformIQ is a bioinformatics tool designed to evaluate the biological distinctiveness of protein isoforms. It supports structural and functional comparisons of isoforms by retrieving sequence metadata directly from UniProtKB’s RESTful API. Designed with usability in mind, IsoformIQ presents results in a format that is intuitive for both biologists and clinicians, bridging the gap between molecular data and clinical interpretation.

Key Functions:

 	fetch_isoforms(protein) retrieves isoform ID and name directly from UniProtKB API
	fetch_isoform_data(isoform) retrieves additional data on isoform directly from UniProtKB API 

Source Code: https://github.com/agarc102/IsoformIQ

Powered by UniProtKB API: https://rest.uniprot.org/uniprotkb/

More Info: https://www.uniprot.org/help/programmatic_access

---

* **BACKGROUND**

Proteomics is the large-scale study of protein structure and function, offering insights into the biological systems of organisms. One key application is identifying the molecular mechanisms underlying disease pathology. By comparing protein expression profiles between healthy and diseased states, researchers can uncover biological pathways involved in disease development.

IsoformIQ was developed as part of a proteomic study led by the Wilmer Eye Institute at Johns Hopkins University and sponsored by the JAEB Center for Health Research. The study focuses on understanding the pathophysiology of idiopathic macular holes. As the research progresses into validating a list of proteins of interest (POIs) discovered through mass spectrometry, one critical task is determining whether different isoforms of a given protein exhibit unique biological characteristics that justify treating them as distinct entities in clinical research. 

This bioinformatic tool addresses the central question: *Are protein isoforms biologically distinct enough to warrant separate consideration in pathogenesis research?*

* **REFERENCE** 
 
Zhang, P., Zhu, M., Zhao, Y., Qian, J., Dufresne, C., Turner, R., Semba, R. D., & Solomon, S. D. (2017).  
*A proteomic approach to understanding the pathogenesis of idiopathic macular hole formation.*  
Clinical Proteomics, 14, 37. [https://doi.org/10.1186/s12014-017-9172-y](https://doi.org/10.1186/s12014-017-9172-y)

---

* **DETAILED USAGE**
  
IsoformIQ is a web-based front-end bioinformatic tool for querying and comparing protein isoforms using UniProtKB.

1. Enter a protein accession in UniProtKB format (either Swiss-Prot or TrEMBL) into the search box.  
   	- Autocomplete suggests valid protein accession IDs from UniProtKB.  

2. Click the "Search" button to retrieve available isoforms.  

3. Select isoforms for comparison.  

4. Click the "Compare" button to view data on each isoform:   
	- Sequence  
   	- Length  
   	- Functional annotations  

5. To search again, click the "Go Back" button to return to the search screen.

---

* **DEMO DATA**

Example protein data can be tested using the following accession numbers:  

	P02458 : Collagen alpha-1(II) chain
		P02458-1 : Isoform 1 of Collagen alpha-1(II) chain
  		P02458-2 : Isoform 2 of Collagen alpha-1(II) chain
		P02458-3 : Isoform 3 of Collagen alpha-1(II) chain
  
	P05388 : Large ribosomal subunit protein uL10
		P05388-1 : Isoform 1 of Large ribosomal subunit protein uL10
		P05388-2 : Isoform 2 of Large ribosomal subunit protein uL10
	
 	P17519 : Protein P1
		P17519-1 : Isoform Protein P1 of Protein P1
		P17520-1 : Isoform RNA-directed RNA polymerase of Protein P1


For additional protein accession numbers, visit UniProtKB's database:  
https://www.uniprot.org/uniprotkb

---

* **ACKNOWLEDGMENTS**


