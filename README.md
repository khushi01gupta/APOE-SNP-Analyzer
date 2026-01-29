APOE SNP Analyzer: Alzheimer’s Risk Simulation
This project is a Python-based simulation designed to demonstrate how clinical researchers and bioinformaticians analyze specific genetic markers—specifically Single Nucleotide Polymorphisms (SNPs)—to assess health risks.

What does this actually do?
This tool focuses on the APOE gene, specifically at the rs429358 locus. This specific spot in our DNA is one of the most significant genetic predictors for late-onset Alzheimer’s disease.

The script simulates a laboratory report:

It takes a patient's genetic input (their alleles).

It identifies whether they carry the E3 (Normal) or E4 (Risk) variant.

It generates a personalized risk assessment based on whether the patient has zero, one, or two copies of the risk allele.

The Science Behind the Code
In the APOE gene, a simple "letter swap" in the DNA sequence changes the amino acid produced:

T (Threonine): Associated with the E3 allele (the most common, neutral variant).

C (Cysteine): Associated with the E4 allele (linked to higher cholesterol and Alzheimer's risk).

Genotype	Allele Combination	Risk Level
E3/E3	Threonine/Threonine	Typical Population Risk
E3/E4	Threonine/Cysteine	Increased Risk
E4/E4	Cysteine/Cysteine	Significantly Increased Risk
How to Use It
The script is lightweight and requires no external libraries (it uses Python's built-in re module).

Run the script:

Bash
python apoe_analyzer.py
Experiment: Open the script and change the patient_input variable in the main() function:

Change it to "TT" to see a baseline result.

Change it to "CC" to see a high-risk result.

Future Roadmap
Planned improvements for this simulation include:

Add rs7412: Combine this with the second SNP that defines the APOE E2, E3, and E4 alleles for a complete profile.

FASTA Parsing: Allow the script to read actual genomic sequences from .fasta files.

Visualization: Create a simple chart showing the statistical risk percentages for each genotype.
