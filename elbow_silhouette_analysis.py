import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import mdtraj as md
import glob

# --- Load your ensemble and compute PCA coords ---
# Replace this section with your actual PCA coordinates loading
pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_Bangla/*.pdb')
traj = md.load(pdb_files)
traj.superpose(traj, 0)
alpha = traj.topology.select('name CA')
coords = traj.xyz[:, alpha, :].reshape(len(traj), -1)

from sklearn.decomposition import PCA
coords_pca = PCA(n_components=10).fit_transform(coords)

# --- Elbow and Silhouette Analysis ---
max_clusters = 20
inertia = []
silhouette_scores = []
ks = list(range(2, max_clusters + 1))

for k in ks:
    kmeans = KMeans(n_clusters=k, random_state=0).fit(coords_pca)
    inertia.append(kmeans.inertia_)
    labels = kmeans.labels_
    sil_score = silhouette_score(coords_pca, labels)
    silhouette_scores.append(sil_score)

# --- Plot ---
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.plot(ks, inertia, marker='o')
plt.xlabel('Number of clusters k')
plt.ylabel('Within-cluster sum of squares (Inertia)')
plt.title('Elbow Method For Optimal k')

plt.subplot(1, 2, 2)
plt.plot(ks, silhouette_scores, marker='o')
plt.xlabel('Number of clusters k')
plt.ylabel('Average Silhouette Score')
plt.title('Silhouette Analysis For Optimal k')

plt.tight_layout()
plt.show()

# --- Suggest Optimal k ---
optimal_clusters_elbow = ks[np.diff(np.diff(inertia)).argmin()+1]  # Approximate elbow
optimal_clusters_silhouette = ks[np.argmax(silhouette_scores)]

print(f"Approximate elbow method suggests k = {optimal_clusters_elbow}")
print(f"Silhouette analysis suggests optimal k = {optimal_clusters_silhouette}")
