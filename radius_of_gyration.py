import mdtraj as md
import glob
import numpy as np
import matplotlib.pyplot as plt

pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_India/*.pdb')
rgs = []

print(f"Number of PDB files found: {len(pdb_files)}")  # Ensure you have 150 files

for pdb in pdb_files:
    try:
        traj = md.load(pdb)
        # Average radius of gyration across all frames
        rg = md.compute_rg(traj).mean()
        rgs.append(rg)
    except Exception as e:
        print(f"Error loading {pdb}: {e}")

rgs = np.array(rgs)

print("Radius of gyration for each structure:", rgs)
if len(rgs) > 0:
    print("Average Rg:", np.mean(rgs))
else:
    print("No radii calculated.")

plt.hist(rgs, bins=20)
plt.xlabel("Radius of Gyration (nm)")
plt.ylabel("Count")
plt.title("Rg Distribution Across 150 Models")
plt.show()
