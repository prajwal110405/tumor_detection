import os
import pandas as pd

def extract_features_from_vcf(vcf_path):
    """
    Parses a VCF file and extracts summary statistics 
    suitable for the machine learning model.
    Falls back to simple robust string parsing.
    """
    if not os.path.exists(vcf_path):
        raise FileNotFoundError(f"VCF file not found: {vcf_path}")
        
    records = []
    with open(vcf_path, 'r') as f:
        for line in f:
            if line.startswith('#'):
                continue
                
            parts = line.strip().split('\t')
            if len(parts) >= 5:
                chrom = parts[0]
                pos = parts[1]
                ref = parts[3]
                alt = parts[4]
                qual = parts[5]
                
                # Determine mutation type
                mut_type = "SNP"
                if len(ref) > len(alt):
                    mut_type = "DEL"
                elif len(ref) < len(alt):
                    mut_type = "INS"
                    
                # Try to parse QUAL as float, otherwise use 0
                try:
                    qual_val = float(qual)
                except ValueError:
                    qual_val = 0.0
                    
                records.append({
                    'chrom': chrom,
                    'pos': pos,
                    'ref': ref,
                    'alt': alt,
                    'qual': qual_val,
                    'type': mut_type
                })
                
    if len(records) == 0:
        return {
            'mutation_count': 0,
            'avg_quality': 0.0,
            'variant_density': 0.0,
            'snp_count': 0,
            'ins_count': 0,
            'del_count': 0
        }
        
    df = pd.DataFrame(records)
    
    # Feature engineering:
    mutation_count = len(df)
    avg_quality = df['qual'].mean()
    
    num_chroms = df['chrom'].nunique()
    variant_density = mutation_count / max(1, num_chroms) # muts per chrom
    
    snp_count = sum(df['type'] == 'SNP')
    ins_count = sum(df['type'] == 'INS')
    del_count = sum(df['type'] == 'DEL')
    
    return {
        'mutation_count': mutation_count,
        'avg_quality': avg_quality,
        'variant_density': variant_density,
        'snp_count': snp_count,
        'ins_count': ins_count,
        'del_count': del_count
    }
