"""Laplaciani di un grafo a partire dalla matrice di adiacenza sparsa W."""
import numpy as np
import scipy.sparse as sp


def laplacian(W):
    """L = D - W."""
    d = np.asarray(W.sum(axis=1)).ravel()
    return (sp.diags(d) - W).tocsr()


def normalized_laplacian(W):
    """L_sym = D^-1/2 (D - W) D^-1/2.

    Coincide con I - D^-1/2 W D^-1/2; i nodi isolati (grado 0) hanno riga nulla.
    """
    d = np.asarray(W.sum(axis=1)).ravel()
    s = np.zeros_like(d)
    s[d > 0] = 1 / np.sqrt(d[d > 0])
    S = sp.diags(s)
    return (S @ laplacian(W) @ S).tocsr()
