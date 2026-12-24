# Community Detection in Networks by Spectral Clustering

## Domanda guida
Quando gli autovettori del Laplaciano di un grafo riescono a recuperare comunità piantate o significative, e come influiscono l'eterogeneità dei gradi e la debole separazione tra comunità?

## Stato
| Milestone | Contenuto | Stato |
|---|---|---|
| M1 | Generazione di reti SBM con etichette note | base fatta, manca l'eterogeneità dei gradi |
| M2 | Laplaciani e verifica delle proprietà | da fare |
| M3 | Partizione a 2 comunità (Fiedler) e a k comunità | da fare |
| M4 | Confronto tra Laplaciano non normalizzato e normalizzato | da fare |
| M5 | Valutazione: ARI/NMI, cut, Ncut, conduttanza | da fare |
| M6 | Rete reale: eigengap, stabilità, tempi, memoria, scelta di k | da fare |

## M1. Generazione delle reti
Codice in `src/sbm.py`, con Python (NumPy, SciPy).

Nello stochastic block model ogni nodo ha un'etichetta nota $c_i$ e gli archi sono indipendenti: la probabilità dell'arco $(i,j)$ è $p_{in}$ se $c_i=c_j$, $p_{out}$ altrimenti. La matrice $W$ è sparsa, simmetrica, binaria e senza self-loop.

Per ogni coppia di blocchi si estrae il numero di archi da una binomiale e poi si scelgono le coppie senza ripetizione.

Con $k$ blocchi di $n$ nodi, grado medio $\bar d$ e frazione attesa di archi esterni $\mu$:

$$p_{in}=\frac{(1-\mu)\,\bar d}{n-1},\qquad p_{out}=\frac{\mu\,\bar d}{n\,(k-1)}$$

Così si può variare la separazione tra comunità tenendo fisso il grado medio.

## Esperimenti richiesti
- Diagramma di recupero al crescere della connettività tra comunità
- Un caso in cui lo spectral clustering ordinario funziona
- Un caso in cui la normalizzazione è essenziale
- Un caso vicino o oltre il limite di rilevabilità
- Discussione: perché una partizione visivamente plausibile non ne prova la significatività statistica

## Diario di avanzamento
- 24/12/2026: creati repository e scheletro del report.
- 24/12/2026: M1, generatore SBM di base (controllo su 2 blocchi da 500 nodi, grado medio 20, μ = 0,2).

## Riferimenti
1. M. Fiedler, "Algebraic Connectivity of Graphs", *Czechoslovak Mathematical Journal* 23(2), 1973. doi:10.21136/CMJ.1973.101168
2. U. von Luxburg, "A Tutorial on Spectral Clustering", *Statistics and Computing* 17, 2007. doi:10.1007/s11222-007-9033-z
3. M. E. J. Newman, "Modularity and Community Structure in Networks", *PNAS* 103(23), 2006. doi:10.1073/pnas.0601602103
