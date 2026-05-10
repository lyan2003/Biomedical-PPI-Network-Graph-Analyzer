# Topological and Biological Analysis of Human Protein-Protein Interaction (PPI) Networks

A comprehensive bioinformatics project focused on analyzing large-scale human Protein-Protein Interaction (PPI) networks using graph theory, biological pathway enrichment, and computational visualization techniques.

---

## 📌 Project Overview

Protein-Protein Interaction (PPI) networks are fundamental for understanding cellular behavior, signaling cascades, and biological organization.
This project builds a complete computational pipeline to analyze a weighted human interactome dataset using advanced graph-theoretic and biological analysis methods.

The project combines:

* Network topology analysis
* Biological pathway enrichment
* Signal propagation tracking
* Hub protein extraction
* Degree distribution analysis
* Multi-threaded biological ID mapping
* Sparse adjacency matrix generation

The implementation was developed using Python and several scientific computing libraries including NetworkX, Matplotlib, SciPy, and Tkinter.

---

## 🎯 Objectives

The project aims to:

* Analyze large-scale human PPI datasets
* Detect highly connected hub proteins
* Simulate biological signaling propagation
* Identify enriched KEGG pathways
* Track shortest biological signal paths
* Analyze local protein neighborhoods
* Visualize network structures effectively
* Convert biological identifiers dynamically
* Export graph topology into machine-learning-friendly formats

---

## 🧬 Dataset

The project uses the **PathLinker 2018 Human Weighted PPI Dataset**, which contains experimentally validated protein interactions.

### Dataset Characteristics

* Weighted directed graph
* ~18,000 proteins
* Interaction confidence scores
* UniProt protein identifiers

---

## ⚙️ Technologies & Libraries

### Programming Language

* Python 3

### Core Libraries

* `NetworkX`
* `Matplotlib`
* `SciPy`
* `NumPy`
* `Requests`
* `Tkinter`
* `Pandas`

### APIs

* KEGG REST API
* UniProt REST API

---

# 📂 Project Features

---

## 1️⃣ Top 30 Hub Proteins Extraction

The project identifies the most connected proteins in the network using degree centrality.

### Process

* Sort proteins by connectivity degree
* Extract top 30 hubs
* Build a subgraph
* Visualize interactions using spring layout

### Visualization Features

* Edge color represents interaction confidence
* High-confidence edges appear darker
* Clear clustered hub representation

### Algorithms Used

* Degree ranking
* Subgraph extraction
* Spring layout visualization

---

## 2️⃣ Ego Network Analysis

Ego networks simulate biological signal propagation around a central protein.

### Features

* Radius-1: direct interactors
* Radius-2: secondary interactors
* Mimics multi-step signaling cascades

### Biological Importance

This helps reconstruct signaling pathways embedded inside the global interactome.

---

## 3️⃣ KEGG Pathway Enrichment Analysis

The project dynamically analyzes biological pathways using the KEGG REST API.

### Pipeline

* Retrieve pathway proteins
* Map KEGG/Entrez IDs to UniProt IDs
* Compute pathway coverage percentage
* Detect the most enriched pathway

### Key Technical Challenge

KEGG uses Entrez IDs while the dataset uses UniProt IDs.
A custom mapping pipeline was implemented to bridge this mismatch.

### Output

* Winning pathway visualization
* Isolated node filtering
* Coverage statistics

---

## 4️⃣ Shortest Path Signal Tracking

Tracks biological signal transduction between source and target proteins.

### Implemented Features

* All shortest paths extraction
* Interaction weight retrieval
* Total path score calculation
* Path serialization to text files

### Output Includes

* Directed pathway visualization
* Edge weight labels
* Structured molecular route reports

### Example

```text
O15530 -> O00141 -> P42336
Total Score = 1.2423
```

---

## 5️⃣ Single Protein Neighborhood Analysis

Analyzes local incoming and outgoing interactions for a target protein.

### Metrics

* Total Degree
* In-Degree
* Out-Degree

### Visualization Encoding

| Node Type        | Color  |
| ---------------- | ------ |
| Target Protein   | Red    |
| Incoming Signals | Blue   |
| Outgoing Signals | Green  |
| Bidirectional    | Purple |

### Generated Outputs

* Structured interaction reports
* Direction-aware visualizations

---

## 6️⃣ Degree Distribution & Hub Ranking

The project performs stochastic topological analysis on sampled proteins.

### Features

* Random node sampling
* Degree ranking
* Histogram generation
* Scale-free topology analysis

### Observation

The network demonstrates a classic power-law distribution where:

* Most proteins have low connectivity
* Few proteins act as major hubs

---

## 7️⃣ Multi-threaded UniProt ID Conversion GUI

A desktop GUI application was developed for biological ID conversion.

### Features

* Batch UniProt ID input
* Multi-threaded API requests
* Dynamic result visualization
* Responsive Tkinter interface

### Output

Maps UniProt IDs into readable human gene names using the UniProt API.

---

## 8️⃣ Sparse Adjacency Matrix Export

The project converts the interactome into an unweighted sparse adjacency matrix.

### Advantages

* Prevents memory overflow
* Machine-learning-ready representation
* Efficient sparse topology storage

### Generated Files

* Adjacency matrix preview
* Node index mapping file

---

# 📊 Generated Outputs

The pipeline generates multiple outputs including:

* Hub protein visualizations
* Ego network graphs
* KEGG pathway visualizations
* Shortest path diagrams
* Degree histograms
* Structured text reports
* Sparse adjacency matrices
* UniProt mapping tables

---

# 🧠 Biological Insights

The analysis reveals several important biological properties:

* Human interactomes exhibit scale-free topology
* Certain proteins function as critical signaling hubs
* Biological pathways can be reconstructed computationally
* Signal propagation can be modeled through graph traversal
* Hub proteins play central roles in cellular communication

---

# 🚀 How to Run

## 1. Clone the Repository

```bash
git clone <repository-link>
cd <repository-folder>
```

---

## 2. Install Dependencies

```bash
pip install networkx matplotlib scipy numpy requests
```

---

## 3. Run the Scripts

Example:

```bash
python main.py
```

or run individual modules separately.

---


## 📂 Project Structure

```text
├── dataset/                  # Source PathLinker 2018 weighted network
├── outputs/                  # Generated reports and visualizations
│   ├── adjacency_matrix_preview.txt
│   ├── given_set_degrees_ranked.txt
│   ├── kegg_p53_signaling_pathway.png
│   ├── matrix_nodes_mapping.txt
│   ├── P62805_connections.txt
│   ├── pathway_visualization.png
│   └── shortest_paths_results.txt
├── .venv/                    # Virtual environment
├── graph_construction.py     # Global network building logic
├── kegg_pathway_analysis.py  # Enrichment analysis & API mapping
├── ego_network_pathway.py    # Localized ego network extraction
├── shortest_paths.py         # Signal tracking algorithms
├── node_connectivity.py      # Upstream/Downstream analysis
├── degree_analysis.py        # Stochastic sampling & histograms
├── id_mapping.py             # Multi-threaded Tkinter GUI
├── adjacency_matrix.py       # Sparse matrix serialization
└── utils.py                  # Shared helper functions
```

---

# 👨‍💻 Team Contributions

| Task                                   | Member        |
| -------------------------------------- | ------------- |
| Single Protein Neighborhood Extraction | Basma Mohamed |
| Shortest Path Signal Tracking          | Rehab Marzouk |
| Top 30 Hub Proteins Visualization      | Salma Ali     |
| Degree Distribution & Ranking          | Lyan Ahmed    |

### Shared Contributions

* KEGG Pathway Enrichment
* Ego Network Analysis
* GUI Development
* Sparse Matrix Conversion
* Dataset Preparation
* Final Report Writing

---

# 📚 References

1. Ritz et al., *PathLinker: multiple routing of pathways from diverse signaling networks*, 2016.
2. Hagberg et al., *Exploring network structure, dynamics, and function using NetworkX*, 2008.
3. Kanehisa & Goto, *KEGG: Kyoto Encyclopedia of Genes and Genomes*, 2000.
4. UniProt Consortium, *UniProt: the universal protein knowledgebase*, 2021.

---

# ✅ Conclusion

This project demonstrates a full computational framework for analyzing biological interaction networks using graph theory and bioinformatics methodologies. By integrating topological analysis, biological enrichment, dynamic visualization, and efficient sparse computation, the pipeline transforms large-scale interactome data into meaningful biological insights suitable for research and future machine learning applications.
