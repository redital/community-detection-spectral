"""Spectral clustering di una rete a partire dalla matrice di adiacenza W."""
import numpy as np
from scipy.sparse.linalg import eigsh
from sklearn.cluster import KMeans

from laplacian import laplacian, normalized_laplacian


def smallest_eigenpairs(W, k, normalized=True, seed=0):
    """I k autovalori più piccoli del Laplaciano e i relativi autovettori."""
    L = normalized_laplacian(W) if normalized else laplacian(W)
    v0 = np.random.default_rng(seed).random(W.shape[0])
    # shift-invert con sigma < 0: L - sigma*I è invertibile
    vals, vecs = eigsh(L.tocsc(), k=k, sigma=-1e-3, which="LM", v0=v0)
    order = np.argsort(vals)
    return vals[order], vecs[:, order]


def fiedler_partition(W, normalized=True):
    """Due comunità dal segno del vettore di Fiedler."""
    _, vecs = smallest_eigenpairs(W, 2, normalized)
    return (vecs[:, 1] > 0).astype(int)


def spectral_clustering(W, k, normalized=True, seed=0):
    """k comunità: k-means sulle righe dei primi k autovettori."""
    _, X = smallest_eigenpairs(W, k, normalized, seed)
    if normalized:  # righe a norma 1 (Ng, Jordan, Weiss)
        norms = np.linalg.norm(X, axis=1, keepdims=True)
        X = X / np.where(norms > 0, norms, 1)
    return KMeans(n_clusters=k, n_init=10, random_state=seed).fit_predict(X)
