import numpy as np
import mdtraj as md
import glob
import matplotlib.pyplot as plt

pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_ensemble_models/*.pdb')
end_to_end_distances = []

print(f"Number of PDB files found: {len(pdb_files)}")  # Ensure you have 150 files

for pdb in pdb_files:
    traj = md.load(pdb)
    ca_indices = traj.topology.select('name CA')
    if len(ca_indices) >= 2:
        first_ca = traj.xyz[0, ca_indices[0]]
        last_ca = traj.xyz[0, ca_indices[-1]]
        dist = np.linalg.norm(last_ca - first_ca)
        end_to_end_distances.append(dist)

print(f"Calculated for {len(end_to_end_distances)} models.")

if len(end_to_end_distances) > 0:
    plt.hist(end_to_end_distances, bins=20)
    plt.xlabel("End-to-End Distance (nm)")
    plt.ylabel("Count")
    plt.title("End-to-End Distance Distribution (All Models)")
    plt.show()
else:
    print("No valid distances found. Check atom naming in your PDBs.")
