# Community Detection in Networks by Spectral Clustering

## Domanda guida
Quando gli autovettori del Laplaciano di un grafo riescono a recuperare comunità piantate o significative, e come influiscono l'eterogeneità dei gradi e la debole separazione tra comunità?

## Stato
| Milestone | Contenuto | Stato |
|---|---|---|
| M1 | Generazione di reti SBM con etichette note | fatta |
| M2 | Laplaciani e verifica delle proprietà | fatta |
| M3 | Partizione a 2 comunità (Fiedler) e a k comunità | da fare |
| M4 | Confronto tra Laplaciano non normalizzato e normalizzato | da fare |
| M5 | Valutazione: ARI/NMI, cut, Ncut, conduttanza | da fare |
| M6 | Rete reale: eigengap, stabilità, tempi, memoria, scelta di k | da fare |

## M1. Generazione delle reti
Codice in `src/sbm.py`, con Python (NumPy, SciPy).

Nello stochastic block model ogni nodo ha un'etichetta nota $c_i$ e gli archi sono indipendenti: la probabilità dell'arco $(i,j)$ è $p_{in}$ se $c_i=c_j$, $p_{out}$ altrimenti. La matrice $W$ è sparsa, simmetrica, binaria e senza self-loop.

Ogni coppia di nodi $i<j$ viene estratta una volta sola.

**Degree-corrected SBM.** Ogni nodo ha un peso $\theta_i$ (media 1) e la probabilità dell'arco diventa $\min(1,\ \theta_i\theta_j\,p)$, con $p=p_{in}$ o $p_{out}$. Con pesi presi da una distribuzione di Pareto pochi nodi hanno moltissimi archi.

Con $k$ blocchi di $n$ nodi, grado medio $\bar d$ e frazione attesa di archi esterni $\mu$:

$$p_{in}=\frac{(1-\mu)\,\bar d}{n-1},\qquad p_{out}=\frac{\mu\,\bar d}{n\,(k-1)}$$

Così si può variare la separazione tra comunità tenendo fisso il grado medio.

## M2. Laplaciani
Codice in `src/laplacian.py`. Con $D$ matrice diagonale dei gradi:

$$L=D-W,\qquad L_{sym}=D^{-1/2}LD^{-1/2}=I-D^{-1/2}WD^{-1/2}$$

Per i nodi isolati la riga di $L_{sym}$ è posta a zero. Il Laplaciano random-walk (opzionale) non è implementato.

Verifica su due blocchi da 200 nodi (grado medio circa 10, μ = 0,1):

| Rete | Matrice | Simmetrica | Autovalori ≥ 0 | Autovalori nulli | Secondo autovalore | Massimo |
|---|---|---|---|---|---|---|
| Uniforme (gradi 4–23) | L | sì | sì | 1 | 1,645 | 24,7 |
| Uniforme | L_sym | sì | sì | 1 | 0,177 | 1,59 |
| Degree-corrected (gradi 1–163) | L | sì | sì | 1 | 0,836 | 164,0 |
| Degree-corrected | L_sym | sì | sì | 1 | 0,171 | 1,62 |

Gli autovalori negativi dell'ordine di $10^{-14}$ sono arrotondamento numerico. Un solo autovalore nullo è coerente con il grafo connesso (una componente). Lo spettro di $L$ cresce con il grado massimo, quello di $L_{sym}$ resta in $[0,2]$.

## Esperimenti richiesti
- Diagramma di recupero al crescere della connettività tra comunità
- Un caso in cui lo spectral clustering ordinario funziona
- Un caso in cui la normalizzazione è essenziale
- Un caso vicino o oltre il limite di rilevabilità
- Discussione: perché una partizione visivamente plausibile non ne prova la significatività statistica

## Diario di avanzamento
- 24/12/2026: creati repository e scheletro del report.
- 24/12/2026: M1, generatore SBM di base (controllo su 2 blocchi da 500 nodi, grado medio 20, μ = 0,2).
- 24/12/2026: M1 completata (degree-corrected) e M2 (Laplaciani e verifiche).

## Riferimenti
1. M. Fiedler, "Algebraic Connectivity of Graphs", *Czechoslovak Mathematical Journal* 23(2), 1973. doi:10.21136/CMJ.1973.101168
2. U. von Luxburg, "A Tutorial on Spectral Clustering", *Statistics and Computing* 17, 2007. doi:10.1007/s11222-007-9033-z
3. M. E. J. Newman, "Modularity and Community Structure in Networks", *PNAS* 103(23), 2006. doi:10.1073/pnas.0601602103
