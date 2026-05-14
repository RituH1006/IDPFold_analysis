import glob, numpy as np
import mdtraj as md
from sklearn.cluster import KMeans
from collections import defaultdict
import os, pathlib

pdb_dir      = '/mnt/d/IDPFold/IDPFold/V_ensemble_models'
n_clusters   = 3          # Change if you have more/fewer clusters
reps_per_cl  = 25
out_dir      = 'cluster_reps'
map_file     = 'rep_index_map.txt'

# Step 1: Find all PDB files
pdb_files = sorted(glob.glob(os.path.join(pdb_dir, '*.pdb')))
if len(pdb_files) == 0:
    raise RuntimeError('No PDBs found, check path!')

traj = md.load(pdb_files)
n_structs = len(pdb_files)

# Step 2: Compute pairwise RMSD matrix
rmsd_mat = np.zeros((n_structs, n_structs))
for i in range(n_structs):
    rmsd_mat[i] = md.rmsd(traj, traj, i)

# Step 3: Cluster on this distance matrix
kmeans = KMeans(n_clusters=n_clusters, random_state=0)
labels = kmeans.fit_predict(rmsd_mat)

# Step 4: For each cluster, pick N most central structures
clusters = defaultdict(list)
for idx, lbl in enumerate(labels):
    clusters[lbl].append(idx)

pathlib.Path(out_dir).mkdir(exist_ok=True)
rep_fns = []
mapping_lines = []

for cl_id, idx_list in clusters.items():
    sub = rmsd_mat[np.ix_(idx_list, idx_list)]
    sums = sub.sum(axis=1)
    ranked = [idx_list[i] for i in np.argsort(sums)]
    chosen = ranked[:reps_per_cl]

    for rank, global_idx in enumerate(chosen, start=1):
        fn_in  = pdb_files[global_idx]
        fn_out = f'{out_dir}/cluster{cl_id}_rep{rank:02d}.pdb'
        md.load(fn_in).save_pdb(fn_out)
        rep_fns.append(fn_out)
        print(f'Saved {fn_out} ← from: {fn_in}')
        mapping_lines.append(f'{fn_out} ← {fn_in}')

# Save mapping file
with open(map_file, 'w') as f:
    f.write('\n'.join(mapping_lines))
print(f'\nTOTAL representatives saved: {len(rep_fns)}')
print(f'Mapping written to: {map_file}')
