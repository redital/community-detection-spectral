# Community Detection in Networks by Spectral Clustering

## Domanda guida
Quando gli autovettori del Laplaciano di un grafo riescono a recuperare comunità piantate o significative, e come influiscono l'eterogeneità dei gradi e la debole separazione tra comunità?

## Stato
| Milestone | Contenuto | Stato |
|---|---|---|
| M1 | Generazione di reti SBM con etichette note | fatta |
| M2 | Laplaciani e verifica delle proprietà | fatta |
| M3 | Partizione a 2 comunità (Fiedler) e a k comunità | fatta |
| M4 | Confronto tra Laplaciano non normalizzato e normalizzato | fatta |
| M5 | Valutazione: ARI/NMI, cut, Ncut, conduttanza | fatta |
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

## M3. Partizione
Codice in `src/clustering.py`.

- **Due comunità:** segno del vettore di Fiedler (autovettore del secondo autovalore più piccolo).
- **k comunità:** k-means sulle righe dei primi k autovettori; con $L_{sym}$ le righe sono prima normalizzate a norma 1.

Gli autovettori sono calcolati con `eigsh` (sparso, shift-invert).

Primo controllo: blocchi da 300 nodi, grado medio 20, una sola rete per caso. ARI = 1 indica recupero perfetto, ARI circa 0 un risultato pari al caso.

| k | μ | Rete | ARI con L | ARI con L_sym |
|---|---|---|---|---|
| 2 | 0,10 | uniforme / dc | 1,00 / 1,00 | 1,00 / 1,00 |
| 2 | 0,25 | uniforme / dc | 0,00 / 0,00 | 0,93 / 0,86 |
| 3 | 0,10 | uniforme / dc | 1,00 / 1,00 | 1,00 / 1,00 |
| 3 | 0,25 | uniforme / dc | 1,00 / 0,00 | 0,99 / 0,98 |

(dc = degree-corrected.) Con comunità ben separate le due versioni coincidono. Con più archi esterni $L$ può fallire. La spiegazione probabile, da verificare in M4, è che il suo autovettore si concentri su pochi nodi di grado basso invece di seguire le comunità.

## M4. Confronto tra $L$ e $L_{sym}$
Script `m4.py`. ARI medio su 5 reti per punto, 600 nodi, grado medio 20, 2 comunità; le barre sono la deviazione standard.

![Diagramma di recupero](figures/m4_recupero.png)

- **Caso facile** (μ ≤ 0,15, blocchi uguali, gradi uniformi): entrambi i metodi recuperano le comunità.
- **Normalizzazione essenziale:** con μ = 0,20 e gradi disuguali $L$ ha ARI 0,00 e $L_{sym}$ 0,97; con blocchi 100 + 500 sono 0,02 e 0,82.
- **Limite di rilevabilità:** per due blocchi uguali e gradi uniformi la soglia teorica dell'SBM sparso è $\mu^*=\tfrac12(1-1/\sqrt{\bar d})\approx 0{,}39$. A μ = 0,40 l'ARI di $L_{sym}$ è 0,05.
- **Perché $L$ fallisce:** in una rete di prova (μ = 0,3, gradi uniformi) separa un solo nodo, di grado 6 (il minimo), dagli altri 599. $L_{sym}$ divide in 305 e 295.

Nel caso 100 + 500 le probabilità $p_{in}$, $p_{out}$ sono quelle di due blocchi da 300: μ non coincide con la frazione di archi esterni di ciascun blocco.

## M5. Misure di qualità
Codice in `src/metrics.py`, script `m5.py`.

- **ARI, NMI:** confronto con le etichette vere (1 = identiche).
- **cut:** numero di archi tra gruppi diversi.
- **Ncut:** $\sum_C \mathrm{cut}(C)/\mathrm{vol}(C)$, dove $\mathrm{vol}(C)$ è la somma dei gradi del gruppo.
- **Conduttanza:** $\max_C \mathrm{cut}(C)/\min(\mathrm{vol}(C),\mathrm{vol}(\bar C))$.

Per le misure di taglio, valori bassi indicano gruppi meglio separati. Una rete per riga, 2 blocchi da 300 nodi, gradi uniformi.

| μ | Partizione | ARI | NMI | cut | Ncut | Conduttanza |
|---|---|---|---|---|---|---|
| 0.1 | vera | 1.00 | 1.00 | 585 | 0.197 | 0.099 |
| 0.1 | L | 1.00 | 1.00 | 585 | 0.197 | 0.099 |
| 0.1 | L_sym | 1.00 | 1.00 | 585 | 0.197 | 0.099 |
| 0.3 | vera | 1.00 | 1.00 | 1764 | 0.600 | 0.302 |
| 0.3 | L | 0.00 | 0.00 | 6 | 1.001 | 1.000 |
| 0.3 | L_sym | 0.76 | 0.65 | 1755 | 0.597 | 0.302 |
| 0.45 | vera | 1.00 | 1.00 | 2683 | 0.906 | 0.454 |
| 0.45 | L | 0.00 | 0.00 | 9 | 1.001 | 1.000 |
| 0.45 | L_sym | 0.00 | 0.00 | 2176 | 0.737 | 0.390 |

- A μ = 0,3 e 0,45 $L$ ha il cut più piccolo (6 e 9 archi), ma Ncut circa 1 e conduttanza 1: stacca pochissimi nodi. Il cut da solo è fuorviante.
- A μ = 0,45 $L_{sym}$ trova un taglio con Ncut 0,737, migliore di quello della partizione vera (0,906), ma con ARI 0. Un buon taglio, da solo, non prova che le comunità siano reali o statisticamente significative: anche il rumore di una rete sparsa offre tagli apparentemente buoni.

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
- 24/12/2026: M3, partizione a 2 e k comunità.
- 24/12/2026: M4, diagramma di recupero e confronto tra $L$ e $L_{sym}$.
- 24/12/2026: M5, misure di qualità.

## Riferimenti
1. M. Fiedler, "Algebraic Connectivity of Graphs", *Czechoslovak Mathematical Journal* 23(2), 1973. doi:10.21136/CMJ.1973.101168
2. U. von Luxburg, "A Tutorial on Spectral Clustering", *Statistics and Computing* 17, 2007. doi:10.1007/s11222-007-9033-z
3. M. E. J. Newman, "Modularity and Community Structure in Networks", *PNAS* 103(23), 2006. doi:10.1073/pnas.0601602103
