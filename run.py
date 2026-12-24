"""Esempio: genera una rete con comunità note e prova a ritrovarle."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from sklearn.metrics import adjusted_rand_score

from clustering import spectral_clustering
from sbm import generate_sbm, pareto_theta, probs_from_degree

# --- Configurazione ---
K = 2                  # numero di comunità (almeno 2)
N = 300                # nodi per comunità
GRADO_MEDIO = 20       # collegamenti medi per nodo
MU = 0.25              # frazione di archi verso altre comunità
GRADI_DISUGUALI = False  # True = degree-corrected SBM
SEED = 0               # cambia per generare una rete diversa
# ----------------------

theta = pareto_theta(N * K, seed=SEED + 1) if GRADI_DISUGUALI else None
p_in, p_out = probs_from_degree(N, K, GRADO_MEDIO, MU)
W, labels = generate_sbm([N] * K, p_in, p_out, theta=theta, seed=SEED)

for nome, norm in (("L", False), ("L_sym", True)):
    pred = spectral_clustering(W, K, normalized=norm, seed=SEED)
    print(f"{nome:6s} ARI = {adjusted_rand_score(labels, pred):.3f}")
