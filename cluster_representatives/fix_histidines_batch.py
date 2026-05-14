import glob
from pdbfixer import PDBFixer
from openmm.app import PDBFile

input_files = sorted(glob.glob('*.pdb'))  # Change as needed
for fname in input_files:
    fixer = PDBFixer(filename=fname)
    fixer.findMissingResidues()
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()  # This adds all missing side-chain atoms
    fixer.addMissingHydrogens()
    outname = 'fixed_' + fname
    with open(outname, 'w') as out:
        PDBFile.writeFile(fixer.topology, fixer.positions, out, keepIds=True)
    print(f'Fixed: {fname} --> {outname}')
