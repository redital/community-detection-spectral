# 19. Community Detection in Networks by Spectral Clustering

**Main topics:** Graph Laplacians; Fiedler vectors; normalized cuts; sparse eigenproblems

**Suggested level:** Medium to high

**Guiding research question.** When can the eigenvectors of a graph Laplacian recover planted or meaningful communities, and how do degree heterogeneity and weak inter-community separation affect the result?

## Problem and learning objectives

Represent a network by a sparse adjacency matrix $W$ and degree matrix $D$. Use eigenvectors of the unnormalized or normalized graph Laplacian to divide vertices into communities. Unlike Project 13, which begins with data points and must construct a similarity graph, this project begins with an observed network: the graph itself is the data. The central issue is whether its connectivity pattern contains a numerically detectable community structure.

## Suggested workflow

* **M1.** Generate stochastic block model networks with known labels. Control community sizes, within- and between-community probabilities, and expected degrees.

* **M2.** Construct $L=D-W$, $L_{sym}=I-D^{-1/2}WD^{-1/2}$, and optionally the random-walk Laplacian. Verify symmetry, positive semidefiniteness, and the multiplicity of the zero eigenvalue.

* **M3.** Implement two-way partitioning using the sign or a threshold of the Fiedler vector. Extend to multiple communities by clustering several eigenvectors.

* **M4.** Compare unnormalized and normalized formulations. Include networks with unequal community sizes and heterogeneous degrees.

* **M5.** Evaluate recovery against planted labels using adjusted Rand index or normalized mutual information. Also report cut, normalized-cut, or conductance values.

* **M6.** Apply the method to one real sparse network. Examine the eigengap, stability under edge perturbations, runtime, memory, and sensitivity to the requested number of communities.

## Minimum experiments and questions

Create a recovery diagram as inter-community connectivity increases. Include a case in which ordinary spectral clustering succeeds, one in which normalization is essential, and one near or beyond the detectable regime. Explain why a visually plausible partition does not by itself establish statistical significance.

**Possible extension:** compare Laplacian spectral clustering with modularity-matrix eigenvectors, a regularized Laplacian, or a non-backtracking spectral method.

## Mini-bibliography

* \[1\] M. Fiedler, "Algebraic Connectivity of Graphs," *Czechoslovak Mathematical Journal*, 23(2), pp. 298-305, 1973. doi:10.21136/CMJ.1973.101168.

* \[2\] U. von Luxburg, "A Tutorial on Spectral Clustering," *Statistics and Computing*, 17, 2007. doi: 10.1007/s11222-007-9033-z.

* \[3\] M. E. J. Newman, "Modularity and Community Structure in Networks," *Proceedings of the National Academy of Sciences*, 103(23), 2006. doi:10.1073/pnas.0601602103.