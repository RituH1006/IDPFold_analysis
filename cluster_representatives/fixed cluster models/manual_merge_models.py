import glob

# Change this line if your PDBs follow a different naming pattern
input_files = sorted(glob.glob('*.pdb'))
output_file = 'ensemble_multi_model.pdb'

with open(output_file, 'w') as outf:
    for idx, fname in enumerate(input_files, 1):
        outf.write(f"MODEL     {idx}\n")
        with open(fname, 'r') as inf:
            for line in inf:
                # Skip END/ENDMDL lines in individual models
                if line.strip() not in ['END', 'ENDMDL']:
                    outf.write(line)
        outf.write("ENDMDL\n")
    outf.write("END\n")
print(f"Merged {len(input_files)} files into {output_file}")
