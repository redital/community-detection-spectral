"""Generatore di reti da stochastic block model (SBM)."""
import numpy as np
import scipy.sparse as sp


def generate_sbm(sizes, p_in, p_out, seed=None):
    """Restituisce (W, labels): adiacenza sparsa simmetrica 0/1 senza self-loop.

    sizes : dimensioni delle comunità
    p_in  : probabilità di arco dentro una comunità
    p_out : probabilità di arco tra comunità diverse
    """
    rng = np.random.default_rng(seed)
    labels = np.repeat(np.arange(len(sizes)), sizes)
    starts = np.concatenate(([0], np.cumsum(sizes)))
    rows, cols = [], []

    for a in range(len(sizes)):
        for b in range(a, len(sizes)):
            na, nb = sizes[a], sizes[b]
            p = p_in if a == b else p_out
            # Coppie candidate nel blocco (solo i < j sulla diagonale)
            n_pairs = na * (na - 1) // 2 if a == b else na * nb
            # Numero di archi binomiale, poi scelta uniforme delle coppie
            m = rng.binomial(n_pairs, p)
            idx = rng.choice(n_pairs, size=m, replace=False)
            if a == b:
                i, j = np.triu_indices(na, k=1)
                i, j = i[idx], j[idx]
            else:
                i, j = np.divmod(idx, nb)
            rows.append(i + starts[a])
            cols.append(j + starts[b])

    rows, cols = np.concatenate(rows), np.concatenate(cols)
    U = sp.coo_matrix((np.ones(rows.size), (rows, cols)), shape=(labels.size,) * 2)
    return (U + U.T).tocsr(), labels


def probs_from_degree(n_per_block, k, mean_degree, mixing):
    """p_in, p_out per k blocchi uguali.

    mixing : frazione attesa degli archi di un nodo che esce dalla comunità
    """
    p_in = (1 - mixing) * mean_degree / (n_per_block - 1)
    p_out = mixing * mean_degree / (n_per_block * (k - 1))
    return p_in, p_out
