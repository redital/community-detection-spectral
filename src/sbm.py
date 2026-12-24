"""Generatore di reti da stochastic block model, anche degree-corrected."""
import numpy as np
import scipy.sparse as sp


def generate_sbm(sizes, p_in, p_out, theta=None, seed=None):
    """Restituisce (W, labels): adiacenza sparsa simmetrica 0/1 senza self-loop.

    sizes : dimensioni delle comunità
    p_in  : probabilità di arco dentro una comunità
    p_out : probabilità di arco tra comunità diverse
    theta : peso di ogni nodo (media 1); None = nodi tutti equivalenti
    """
    rng = np.random.default_rng(seed)
    labels = np.repeat(np.arange(len(sizes)), sizes)
    n = labels.size
    theta = np.ones(n) if theta is None else np.asarray(theta, dtype=float)

    rows, cols = [], []
    for i in range(n - 1):  # solo coppie i < j
        p = np.where(labels[i + 1:] == labels[i], p_in, p_out)
        p = p * theta[i] * theta[i + 1:]  # se supera 1, l'arco è certo
        j = i + 1 + np.flatnonzero(rng.random(n - i - 1) < p)
        rows.append(np.full(j.size, i))
        cols.append(j)

    rows, cols = np.concatenate(rows), np.concatenate(cols)
    U = sp.coo_matrix((np.ones(rows.size), (rows, cols)), shape=(n, n))
    return (U + U.T).tocsr(), labels


def pareto_theta(n, alpha=2.5, seed=None):
    """Pesi molto disuguali (pochi nodi con tanti archi), normalizzati a media 1."""
    rng = np.random.default_rng(seed)
    theta = rng.pareto(alpha, n) + 1
    return theta / theta.mean()


def probs_from_degree(n_per_block, k, mean_degree, mixing):
    """p_in, p_out per k blocchi uguali.

    mixing : frazione attesa degli archi di un nodo che esce dalla comunità
    """
    p_in = (1 - mixing) * mean_degree / (n_per_block - 1)
    p_out = mixing * mean_degree / (n_per_block * (k - 1))
    return p_in, p_out
