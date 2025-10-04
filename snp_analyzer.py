import re

# --- Project Configuration ---
# Target Gene: APOE (Apolipoprotein E)
# SNP Locus: rs429358 (This is a key locus defining APOE risk alleles)
# The risk allele at this position is C (Cysteine) instead of T (Threonine).

# Define the reference (wild-type) sequence window around the SNP site
REFERENCE_SEQUENCE = "ATGCAGCGGACGTGCGCGGCCGCG"
SNP_POSITION_INDEX = 8  # T is at index 8 of the reference sequence

def analyze_genotype(patient_genotype):
    """
    Analyzes a patient's sequence at the APOE SNP locus and determines their genotype
    based on the presence of the T (E4 risk) or C (E3 normal) allele.
    
    Args:
        patient_genotype (str): The patient's two alleles at the SNP position (e.g., "TC" or "TT").
    
    Returns:
        tuple: (allele_report, risk_assessment)
    """
    # Alleles are typically defined by the most common (wild-type) amino acid.
    # The SNP position corresponds to the 112th amino acid in the APOE protein.
    
    # E4 Risk Allele: C (Cysteine) at SNP position (High risk)
    # E3 Normal Allele: T (Threonine) at SNP position (Normal risk)
    
    # 1. Count the alleles present in the patient's sequence at the SNP position
    allele_1 = patient_genotype[0].upper()
    allele_2 = patient_genotype[1].upper()
    
    c_count = patient_genotype.upper().count('C')
    t_count = patient_genotype.upper().count('T')
    
    # 2. Determine the APOE genotype based on the alleles found
    if c_count == 2:
        genotype = "E4/E4 (Cysteine/Cysteine)"
        risk = "Significantly Increased Risk"
    elif c_count == 1 and t_count == 1:
        genotype = "E3/E4 (Threonine/Cysteine)"
        risk = "Increased Risk"
    elif t_count == 2:
        genotype = "E3/E3 (Threonine/Threonine)"
        risk = "Typical Population Risk"
    else:
        genotype = "Inconclusive/Other Allele"
        risk = "Requires Further Analysis"

    allele_report = f"Allele 1: {allele_1}, Allele 2: {allele_2}"
    return allele_report, genotype, risk

def main():
    """
    Simulates a genetic test and reports the results.
    """
    # --- SIMULATED PATIENT DATA ---
    # This simulates receiving the patient's two alleles for the SNP.
    # Note: Genotypes are typically shown as two letters (e.g., 'TC', 'TT', 'CC') 
    # because humans have two copies of each chromosome.
    
    # You can change this input to test different risk profiles:
    # 1. Normal Risk: 'TT'
    # 2. Increased Risk: 'TC'
    # 3. Highest Risk: 'CC'
    
    patient_input = "TC"  
    
    allele_report, genotype, risk = analyze_genotype(patient_input)
    
    # --- Generate Report ---
    print("\n" + "="*50)
    print("APOE SNP Analyzer for Alzheimer's Risk")
    print("="*50)
    print("Personalized Medicine Simulation")
    print("-" * 25)
    
    print(f"Gene Locus Analyzed: APOE (rs429358)")
    print(f"Genotype Input: {patient_input}")
    print(f"Alleles Found: {allele_report}")
    
    print("\n--- Risk Assessment ---")
    print(f"APOE Genotype: {genotype}")
    print(f"Estimated Risk: {risk}")
    
    # Optional: Brief explanation for context
    if 'E4/E4' in genotype:
        print("\nNote: The C (Cysteine) allele is associated with increased risk. Two copies (E4/E4) confer the highest risk.")
    elif 'E3/E4' in genotype:
        print("\nNote: The presence of one E4 (Cysteine) allele increases lifetime risk compared to E3/E3.")
    else:
        print("\nNote: The E3/E3 (Threonine/Threonine) genotype is considered the neutral or protective baseline.")

    print("="*50)

if __name__ == "__main__":
    main()
s