"""Misure di qualità di una partizione che non richiedono le etichette vere."""
import numpy as np


def partition_metrics(W, pred):
    """cut: archi tra gruppi diversi; ncut: somma di cut(C)/vol(C);
    conduttanza: la peggiore (massima) tra i gruppi."""
    d = np.asarray(W.sum(axis=1)).ravel()
    cut_tot, ncut, cond = 0.0, 0.0, []
    for c in np.unique(pred):
        x = (pred == c).astype(float)
        vol = d @ x
        cut = vol - x @ (W @ x)  # archi che escono dal gruppo
        cut_tot += cut
        other = d.sum() - vol
        ncut += cut / vol if vol > 0 else 0.0
        cond.append(cut / min(vol, other) if min(vol, other) > 0 else 1.0)
    return {"cut": cut_tot / 2, "ncut": ncut, "conduttanza": max(cond)}
