'''import mdtraj as md
import glob
import numpy as np
from sklearn.cluster import KMeans
from collections import defaultdict

# 1. Load and superpose the ensemble
pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_ensemble_models/*.pdb')
if not pdb_files:
    raise SystemExit("No PDB files found! Check your directory path.")

traj = md.load(pdb_files)
traj.superpose(traj, 0)

# 2. Select Cα atoms for RMSD calculations
atom_indices = traj.topology.select('name CA')

# 3. Compute full pairwise RMSD matrix
N = len(traj)
dmat = np.zeros((N, N))
for i in range(N):
    # RMSD of all frames vs frame i on Cα atoms
    dmat[i] = md.rmsd(traj, traj, i, atom_indices=atom_indices)

# 4. Cluster using KMeans on distance matrix
kmeans = KMeans(n_clusters=15, random_state=0).fit(dmat)
labels = kmeans.labels_

# 5. Identify centroids per cluster
clusters = defaultdict(list)
centroids = {}
for idx, lab in enumerate(labels):
    clusters[lab].append(idx)

for lab, indices in clusters.items():
    submat = dmat[np.ix_(indices, indices)]
    # Sum distances for each candidate and pick the minimal
    best_local = np.argmin(submat.sum(axis=1))
    centroid_idx = indices[best_local]
    centroids[lab] = centroid_idx
    print(f"Cluster {lab} centroid index: {centroid_idx}, file: {pdb_files[centroid_idx]}")

# 6. Write out centroid PDB files
for lab, idx in centroids.items():
    src = pdb_files[idx]
    dst = f'centroid_cluster{lab}.pdb'
    with open(src) as f_in, open(dst, 'w') as f_out:
        f_out.write(f_in.read())
    print(f"Wrote centroid for cluster {lab}: {dst}")'''

import mdtraj as md
import glob
import numpy as np
from sklearn.cluster import AgglomerativeClustering
from collections import defaultdict

# 1. Load and superpose the ensemble
pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_Bangla/*.pdb')
if not pdb_files:
    raise SystemExit("No PDB files found! Check your directory path.")

traj = md.load(pdb_files)
traj.superpose(traj, 0)

# 2. Select Cα atoms for RMSD calculations
atom_indices = traj.topology.select('name CA')

# 3. Compute full pairwise RMSD matrix
N = len(traj)
dmat = np.zeros((N, N))
for i in range(N):
    dmat[i] = md.rmsd(traj, traj, i, atom_indices=atom_indices)

# 4. Agglomerative Clustering (average linkage, precomputed RMSD)
clustering = AgglomerativeClustering(
    n_clusters=15,
    metric='precomputed',
    linkage='average'
)
labels = clustering.fit_predict(dmat)

# 5. Identify centroids per cluster (medoid = minimal sum RMSD)
clusters = defaultdict(list)
centroids = {}
for idx, lab in enumerate(labels):
    clusters[lab].append(idx)

for lab, indices in clusters.items():
    submat = dmat[np.ix_(indices, indices)]
    best_local = np.argmin(submat.sum(axis=1))
    centroid_idx = indices[best_local]
    centroids[lab] = centroid_idx
    print(f"Cluster {lab} centroid index: {centroid_idx}, file: {pdb_files[centroid_idx]}")

# 6. Write out centroid PDB files
for lab, idx in centroids.items():
    src = pdb_files[idx]
    dst = f'centroid_cluster{lab}.pdb'
    with open(src) as f_in, open(dst, 'w') as f_out:
        f_out.write(f_in.read())
    print(f"Wrote centroid for cluster {lab}: {dst}")

