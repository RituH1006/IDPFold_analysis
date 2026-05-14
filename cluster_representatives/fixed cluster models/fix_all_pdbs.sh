#!/usr/bin/env bash
mkdir -p fixed_pdbs

for pdb in *.pdb; do
  base=$(basename "$pdb" .pdb)
  echo "Fixing $pdb → fixed_pdbs/${base}_fixed.pdb"
  pdbfixer "$pdb" \
    --add-atoms all \
    --replace-nonstandard \
    --add-residues \
    --keep-heterogens none \
    --add-atoms heavy \
    --add-atoms hydrogen \
    --output "fixed_pdbs/${base}_fixed.pdb"
done
