<!DOCTYPE html>
<html lang="en">
	<head>
		<meta charset="utf-8">
		<title>Protein Comparison Tool</title>

		<!--[if IE]>
		<script src="http://bfx3.aap.jhu.edu/agarc102/project/isoforms.cgi"></script>
		<![endif]-->
		<link rel="stylesheet" type="text/css" href="css/style.css" />
		<link rel="stylesheet" type="text/css" href="https://ajax.googleapis.com/ajax/libs/jqueryui/1.12.1/themes/smoothness/jquery-ui.css"/>
		<script type="text/javascript" src="https://ajax.googleapis.com/ajax/libs/jquery/1.12.1/jquery.min.js"></script>
		<script type="text/javascript" src="https://ajax.googleapis.com/ajax/libs/jqueryui/1.12.1/jquery-ui.min.js"></script>
		<script type="text/javascript" src="js/search.js"></script>
	</head>

	<body id="home">
	    <h1>Protein Isoform Comparison Tool</h1>

		<!-- Search form to query protein accession -->
		<form name="protein_search" id="protein_search" method='get' action='./isoforms.cgi' >

			<!-- Text box to promt user for protein accession -->
			<br> <br>
		    <label for="protein">Enter Protein Accession Here</label>
		    <input id="protein" type="text" name="protein" value="" autofocus="autofocus" placeholder="P02458" list="protein-suggestions"/>
			
			<!-- Datalist for autocomplete dropdown -->
			<datalist id="protein-suggestions"></datalist>

		    <!-- Search button to trigger search-->
			<button type="submit" id="search">Search</button>
		</form>

		<p1>Note: Accession must be in UniProtKB format (Swiss-Prot e.g. P02458 or TrEMBL e.g. A0AAG2UUW0)</p1>

		<!-- Display list of isoforms -->
		<div id="isoform-list"></div>
	  
	</body>

</html>
