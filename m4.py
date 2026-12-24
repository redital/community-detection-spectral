"""M4: confronto tra L e L_sym al crescere di mu (diagramma di recupero)."""
import sys
from pathlib import Path

ROOT = Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import adjusted_rand_score

from clustering import spectral_clustering
from sbm import generate_sbm, pareto_theta, probs_from_degree

# --- Configurazione ---
GRADO_MEDIO = 20
MU = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50]
RIPETIZIONI = 5   # reti diverse per ogni punto
CASI = {          # titolo: (dimensioni delle comunità, gradi disuguali)
    "Uguali, uniforme": ([300, 300], False),
    "Uguali, degree-corrected": ([300, 300], True),
    "100 + 500, uniforme": ([100, 500], False),
}
# ----------------------

fig, axes = plt.subplots(1, len(CASI), figsize=(12, 3.5), sharey=True)
for ax, (titolo, (sizes, dc)) in zip(axes, CASI.items()):
    n = sum(sizes)
    res = np.zeros((2, len(MU), RIPETIZIONI))
    for a, mu in enumerate(MU):
        p_in, p_out = probs_from_degree(n // 2, 2, GRADO_MEDIO, mu)
        for r in range(RIPETIZIONI):
            theta = pareto_theta(n, seed=100 + r) if dc else None
            W, labels = generate_sbm(sizes, p_in, p_out, theta=theta, seed=r)
            for m, norm in enumerate((False, True)):
                pred = spectral_clustering(W, 2, normalized=norm, seed=r)
                res[m, a, r] = adjusted_rand_score(labels, pred)
    for m, nome in enumerate(("L", "L_sym")):
        ax.errorbar(MU, res[m].mean(1), res[m].std(1), marker="o", capsize=3, label=nome)
        print(f"{titolo:26s} {nome:6s}", " ".join(f"{v:.2f}" for v in res[m].mean(1)))
    if sizes[0] == sizes[1] and not dc:  # soglia teorica per due blocchi uguali
        ax.axvline((1 - 1 / np.sqrt(GRADO_MEDIO)) / 2, ls="--", c="gray", label="soglia teorica")
    ax.set(title=titolo, xlabel="mu")
    ax.legend()
axes[0].set_ylabel("ARI medio")
fig.tight_layout()
fig.savefig(ROOT / "figures" / "m4_recupero.png", dpi=130)
