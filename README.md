# Topological and Biological Analysis of Human PPI Networks

This project implements a multi-layered computational pipeline designed to analyze and visualize the human **Protein-Protein Interaction (PPI)** interactome. Leveraging graph-theoretic algorithms, the system extracts biologically significant insights from weighted datasets, bridging the gap between raw interaction data and actionable bioinformatics.

---

##  Key Features

* 
**Topological Sub-sampling**: Isolates and visualizes the top 30 hub proteins using optimized spring-layout algorithms.


* 
**Ego Network Extraction**: Mathematically simulates signal propagation by retrieving primary ($r=1$) and secondary ($r=2$) interactors around a central target protein.


* 
**Pathway Enrichment Analysis**: Dynamically identifies the most statistically representative pathways within the dataset via the **KEGG REST API**.


* 
**Shortest Path Tracking**: Traces acyclic signal transduction routes between specific proteins, calculating total path scores based on interaction weights.


* 
**Directed Neighborhood Analysis**: Discriminates between upstream and downstream biological signaling for individual nodes, utilizing color-coded visualizations.


* 
**Multi-threaded ID Conversion GUI**: A custom **Tkinter** desktop application that batch-maps UniProt IDs to Gene Names using the UniProt API without UI freezing.


* 
**Machine Learning Readiness**: Converts massive networks into unweighted, structural sparse matrices using `scipy_sparse_array` to prevent memory overflow.



---

##  Tech Stack

* 
**Language**: Python 3 


* **Libraries**:
* 
`NetworkX`: For graph construction and topological manipulations.


* 
`Matplotlib`: For data visualization and frequency distribution plots.


* 
`Tkinter`: For the desktop graphical user interface.


* 
`SciPy`: For sparse matrix serialization.




* 
**APIs**: KEGG REST API , UniProt REST API.



---

##  Methodology & Analysis

### Dataset

The project utilizes the **PathLinker 2018** human-ppi-weighted network, which contains experimentally validated interactions.

### ID Mapping Bridge

One of the primary technical challenges addressed was the discrepancy between identifier databases. The pipeline includes an algorithmic bridge to map **KEGG/Entrez IDs** to **UniProt accessions** on-the-fly.

### Degree Distribution

To evaluate macroscopic topology, the system performs stochastic sampling of 200 nodes. The resulting degree frequency distribution confirms the **scale-free** nature of the interactome, where most proteins have few connections while a select few act as critical hubs.

---

##  Contributors

This project was developed at **Cairo University, Systems and Biomedical Engineering Department**, under the supervision of Dr. Ibrahim Youssef.

| Member Name | Core Contribution |
| --- | --- |
| **Basma Mohamed** | Single Protein Neighborhood Extraction 

 |
| **Rehab Marzouk** | Shortest Path Signal Tracking 

 |
| **Salma Ali** | Top 30 Hub Proteins Extraction & Visualization 

 |
| **Lyan Ahmed** | Degree Distribution and Hub Ranking 

 |

All members contributed equally to the GUI development, Matrix conversion, Ego network extraction, and KEGG enrichment analysis.
