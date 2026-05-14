import mdtraj as md
import glob
import numpy as np
from sklearn.cluster import KMeans

# 1) Load and align once
pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_Bangla/*.pdb')
traj = md.load(pdb_files)
traj.superpose(traj, 0)

# 2) Flatten coordinates (only Cα to reduce size)
alpha = traj.topology.select('name CA')
coords = traj.xyz[:, alpha, :].reshape(len(traj), -1)

# 3) Reduce dimension with PCA (optional)
from sklearn.decomposition import PCA
coords_pca = PCA(n_components=10).fit_transform(coords)

# 4) Cluster
kmeans = KMeans(n_clusters=15, random_state=0).fit(coords_pca)
labels = kmeans.labels_

# 5) Report
from collections import defaultdict
clusters = defaultdict(list)
for idx, label in enumerate(labels):
    clusters[label].append(idx)
for cid, inds in clusters.items():
    print(f"Cluster {cid}:")
    for i in inds:
        print("  ", pdb_files[i])
