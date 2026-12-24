"""M5: valutazione con etichette vere (ARI, NMI) e senza (cut, Ncut, conduttanza)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

from clustering import spectral_clustering
from metrics import partition_metrics
from sbm import generate_sbm, probs_from_degree

# --- Configurazione ---
N = 300            # nodi per comunità (2 comunità)
GRADO_MEDIO = 20
MU = [0.1, 0.3, 0.45]
SEED = 0
# ----------------------

print("| μ | Partizione | ARI | NMI | cut | Ncut | Conduttanza |")
print("|---|---|---|---|---|---|---|")
for mu in MU:
    W, labels = generate_sbm([N, N], *probs_from_degree(N, 2, GRADO_MEDIO, mu), seed=SEED)
    partizioni = {
        "vera": labels,
        "L": spectral_clustering(W, 2, normalized=False, seed=SEED),
        "L_sym": spectral_clustering(W, 2, normalized=True, seed=SEED),
    }
    for nome, pred in partizioni.items():
        m = partition_metrics(W, pred)
        print(f"| {mu} | {nome} | {adjusted_rand_score(labels, pred):.2f} "
              f"| {normalized_mutual_info_score(labels, pred):.2f} "
              f"| {m['cut']:.0f} | {m['ncut']:.3f} | {m['conduttanza']:.3f} |")
