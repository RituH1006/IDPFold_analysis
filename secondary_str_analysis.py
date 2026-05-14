import numpy as np
import mdtraj as md
import glob
import matplotlib.pyplot as plt
from collections import Counter

pdb_files = glob.glob('/mnt/d/IDPFold/IDPFold/V_ensemble_models/*.pdb')
total_counts = Counter()

for pdb in pdb_files:
    try:
        traj = md.load(pdb)
        ss = md.compute_dssp(traj)
        ss_flat = ss.flatten()
        # Convert numpy strings to Python strings for compatibility
        ss_flat = [str(s) for s in ss_flat]
        total_counts.update(ss_flat)
    except Exception as e:
        print(f"Error analyzing {pdb}: {e}")

# Aggregate similar coil codes ('C' and ' ' both indicate coil)
coil_count = total_counts.get('C', 0) + total_counts.get(' ', 0)
ss_for_plot = {
    'Alpha helix': total_counts.get('H', 0),
    'Beta strand': total_counts.get('E', 0),
    '3-10 helix': total_counts.get('G', 0),
    'Pi helix': total_counts.get('I', 0),
    'Beta bridge': total_counts.get('B', 0),
    'Turn': total_counts.get('T', 0),
    'Bend': total_counts.get('S', 0),
    'Coil/Loop': coil_count
}

labels = list(ss_for_plot.keys())
counts = list(ss_for_plot.values())
total = sum(counts)
fractions = [c / total for c in counts]

plt.figure(figsize=(8, 5))
plt.bar(labels, fractions)
plt.ylabel('Fraction')
plt.title('Ensemble-Averaged Secondary Structure Content')
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
