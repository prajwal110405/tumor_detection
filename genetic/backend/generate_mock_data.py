import os
import pandas as pd
import numpy as np

def generate():
    os.makedirs('data', exist_ok=True)
    
    # 1. Generate sample.vcf
    vcf_content = """##fileformat=VCFv4.2
##source=MockVCFGenerator
##INFO=<ID=DP,Number=1,Type=Integer,Description="Total Depth">
##FORMAT=<ID=GT,Number=1,Type=String,Description="Genotype">
#CHROM\tPOS\tID\tREF\tALT\tQUAL\tFILTER\tINFO\tFORMAT\tSAMPLE
chr1\t1000\t.\tA\tT\t50.5\tPASS\tDP=100\tGT\t0/1
chr1\t2000\t.\tC\tG\t60.0\tPASS\tDP=120\tGT\t1/1
chr2\t500\t.\tG\tA\t40.2\tPASS\tDP=80\tGT\t0/1
chr3\t1500\t.\tA\tAA\t90.1\tPASS\tDP=200\tGT\t0/1
chr4\t2200\t.\tAGC\tA\t85.0\tPASS\tDP=150\tGT\t1/1
"""
    with open('data/sample.vcf', 'w') as f:
        f.write(vcf_content)
    print("Created mock sample VCF at data/sample.vcf")

    # 2. Generate mock tabular data representing processed VCFs for training models
    np.random.seed(42)
    n_samples = 1000
    
    # Simulating features we extract from VCFs
    data = {
        'mutation_count': np.random.randint(10, 500, n_samples),
        'avg_quality': np.random.uniform(20.0, 100.0, n_samples),
        'variant_density': np.random.uniform(0.01, 5.0, n_samples),
        'snp_count': np.random.randint(5, 400, n_samples),
        'ins_count': np.random.randint(0, 50, n_samples),
        'del_count': np.random.randint(0, 50, n_samples),
        # 1 = Tumor, 0 = No Tumor
        'target': np.random.choice([0, 1], n_samples, p=[0.6, 0.4]) 
    }
    
    # Let's introduce some correlation so the model can actually learn something
    # If it's a tumor (1), let's increase the mutation density and count
    df = pd.DataFrame(data)
    df.loc[df['target'] == 1, 'mutation_count'] += np.random.randint(100, 300, sum(df['target'] == 1))
    df.loc[df['target'] == 1, 'variant_density'] += np.random.uniform(1.0, 3.0, sum(df['target'] == 1))
    df.loc[df['target'] == 1, 'snp_count'] += np.random.randint(50, 200, sum(df['target'] == 1))
    
    df.to_csv('data/mock_training_data.csv', index=False)
    print("Created mock training CSV at data/mock_training_data.csv")

if __name__ == '__main__':
    generate()
