# Biomedical Human Protein-Protein Interaction Network Graph Analyzer

A graph-theoretic computational biology pipeline engineered to analyze, visualize, and profile large-scale directed and weighted human Protein-Protein Interaction (PPI) networks. Utilizing the PathLinker 2018 human interactome, this suite maps experimental confidence scores onto topological graph properties, tracks acyclic molecular signal transduction routes, extracts localized signaling cascading hubs, bridges cross-database identifier discrepancies, and runs an asynchronous desktop user interface for multi-threaded biological data translation.

---

## Technical Pipeline Architecture

The application operates as a modular bioinformatics pipeline capable of digesting dense interaction matrices and distilling actionable biological insights through targeted sub-sampling and API communication modules.

```text
+---------------------------------------------------------------------------------------+
|                               GLOBAL PATHLINKER INTERACTOME                           |
|                    (~18,000 Nodes, Directed Confidences, UniProt Accessions)          |
+---------------------------------------------------------------------------------------+
                                           |
         +---------------------------------+---------------------------------+
         |                                 |                                 |
         v                                 v                                 v
+-----------------------+       +-----------------------+       +-----------------------+
|  TOPOLOGICAL ANALYSIS |       |   PATHWAY ENRICHMENT  |       |  SERIALIZATION & GUI  |
| - graph_construction  |       | - kegg_pathway        |       | - id_mapping (GUI)    |
| - ego_network_pathway |       | - node_connectivity   |       | - adjacency_matrix    |
| - degree_analysis     |       | - shortest_paths      |       | - utils (Helpers)     |
+-----------------------+       +-----------------------+       +-----------------------+
         |                                 |                                 |
         +---------------------------------+---------------------------------+
                                           |
                                           v
+---------------------------------------------------------------------------------------+
|                                   OUTPUT GENERATION                                   |
|               (Statistical Reports, Vector Maps, Compressed Sparse Matrices)          |
+---------------------------------------------------------------------------------------+

```

---

## Technical Feature Implementation Matrix

### 1. Global Network Construction and Macro Topology (graph_construction.py)

This module isolates the primary topological skeleton of the interactome. It programmatically filters the most highly connected elements to map out the Top 30 Central Hubs. The structural clusters are arranged via an optimized Fruchterman-Reingold layout algorithm (spring layout) with a customized expansion constraint to prevent node occlusion. Experimental confidence indices are translated into visual edge weights mapped onto continuous color gradients.

### 2. Functional Enrichment and Cross-Database Mapping (kegg_pathway_analysis.py)

Establishes a direct bridge to the remote KEGG REST API to ingest dynamic biological pathway properties. It executes an on-the-fly identifier translation mechanism that maps human Entrez gene identifiers onto standardized UniProt accession numbers. The module screens the sub-sampled graph to determine structural coverage ratios and automatically purges unlinked isolated nodes before parsing the active network.

### 3. Localized Signal Isolation (ego_network_pathway.py)

Extracts local neighborhoods (Ego Networks) centered around key target regulatory proteins, such as P04637 (p53), bounded by an operational radius of two degrees ($r=2$). This extraction strategy allows the visualization of multi-step downstream and upstream signaling cascades that are typically masked within the massive global interactome matrix.

### 4. Acyclic Molecular Route Optimization (shortest_paths.py)

Determines direct, loop-free signal propagation routes between user-specified source and target protein nodes using directional shortest path algorithms. The execution engine computes the cumulative structural viability score across all available parallel pathways and serializes step-by-step molecular traversal reports into flat text files.

### 5. Neighborhood Directional Sorting (node_connectivity.py)

Dissects local neighborhood boundaries for specific target proteins (such as P62805). It differentiates purely upstream signal suppliers from downstream functional substrates by evaluating the mathematical in-degree and out-degree vectors of the graph, storing sorted relational arrays for biological analysis.

### 6. Stochastic Sampling and Connectivity Profiling (degree_analysis.py)

Performs uniform random sampling across the active database nodes to construct empirical degree distributions. By generating frequency histograms, this script provides the statistical validation necessary to verify whether the underlying biological network conforms to the scale-free power-law models characteristic of real-world metabolic interactomes.

### 7. Asynchronous Desktop Interface Hub (id_mapping.py)

A graphical desktop client constructed with Tkinter to manage multi-target batch inquiries. To maintain interface responsiveness and prevent window freezing during heavy network communication operations, all remote database transactions targeting the UniProt web service are offloaded to asynchronous background processing threads.

### 8. Compressed Memory Optimization (adjacency_matrix.py)

Translates the entire structural topology of the directed graph into an unweighted binary state. To optimize system memory utilization and avoid buffer overflows associated with creating high-dimensional dense matrices, it converts the network layout into a Compressed Sparse Row (CSR) array layout via Scipy, exporting a structural text preview alongside exact node indexing maps.

---

## Analytical and Mathematical Formulations

### 1. Path Feasibility Summation

The biological validation metric of a given acyclic molecular signaling route $P$ containing a sequence of interacting nodes $(u, v)$ is calculated by aggregating the individual edge confidences:


$$S_{\text{path}} = \sum_{(u,v) \in P} w_{u,v}$$

Where $w_{u,v}$ represents the normalized interaction confidence factor extracted from the primary input matrix.

### 2. Quantitative Pathway Coverage Percentage

The density representation of a target metabolic pathway within the sub-sampled database is determined by the intersection score of the node sets:


$$\text{Coverage Percentage} = \left( \frac{|V_{\text{pathway}} \cap V_{\text{dataset}}|}{|V_{\text{pathway}}|} \right) \times 100\%$$

### 3. Power-Law Network Scaling Bounds

The scale-free nature of the interactome is verified via degree distribution analysis, confirming that the probability $P(k)$ of a node possessing $k$ connections asymptotically follows the scale-invariant distribution:


$$P(k) \sim k^{-\gamma}$$

---

## Empirical Analytical Results and Visualizations

Below is the structured empirical results gallery showcasing the topological models, network visualizations, and graphical user interface generated by the analytical execution pipeline.

<table>
  <tr>
    <td width="50%" valign="top"><p align="center"><b>1. Macro Topology Central Hubs</b></p></td>
    <td width="50%" valign="top"><p align="center"><b>2. Signal Cascade Extraction</b></p></td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://github.com/user-attachments/assets/b2f4fd1f-3fc5-4c14-aaf4-e1d60a70605c" alt="Top 30 Hub Proteins Network" style="width: 100%; height: 100%; object-fit: cover;" />
    </td>
    <td width="50%" valign="top">
      <img src="https://github.com/user-attachments/assets/28b163ec-12f2-492a-a8b3-6cc7995d4e24" alt="Ego Network Visual Representation" style="width: 100%; height: 100%; object-fit: cover;" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <p><i>Network visualization of the Top 30 Hub Proteins. Edge colors represent interaction confidence ranging from low (yellow) to high (dark red).</i></p>
    </td>
    <td width="50%" valign="top">
      <p><i>Ego Network visualization simulating multi-step signaling pathways around a central target protein.</i></p>
    </td>
  </tr>

  <tr>
    <td width="50%" valign="top"><p align="center"><b>3. KEGG Pathway Enrichment Map</b></p></td>
    <td width="50%" valign="top"><p align="center"><b>4. Acyclic Shortest Path Routing</b></p></td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://github.com/user-attachments/assets/a0fd34b6-429d-4e2b-9b56-90eb5c299c32" alt="KEGG Pathway Enrichment Map" style="width: 100%; height: 100%; object-fit: cover;" />
    </td>
    <td width="50%" valign="top">
      <img src="https://github.com/user-attachments/assets/b2ef93fa-5523-4513-bcd2-2ca0c60d59af" alt="Acyclic Shortest Path Isolation" style="width: 100%; height: 100%; object-fit: cover;" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <p><i>Visualized sub-network of the maximally enriched KEGG pathway, successfully mapped to our dataset after filtering isolated nodes.</i></p>
    </td>
    <td width="50%" valign="top">
      <p><i>Acyclic shortest path isolated between source and target proteins. Edge labels display the specific interaction weights.</i></p>
    </td>
  </tr>

  <tr>
    <td width="50%" valign="top"><p align="center"><b>5. Directional Neighborhood Profiling</b></p></td>
    <td width="50%" valign="top"><p align="center"><b>6. Scale-Free Verification Histogram</b></p></td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="https://github.com/user-attachments/assets/dc417c0b-f659-4f51-816a-ee9e8a7b93d2" alt="Directed Interaction Neighborhood Map" style="width: 100%; height: 100%; object-fit: cover;" />
    </td>
    <td width="50%" valign="top">
      <img src="https://github.com/user-attachments/assets/dd1f2b85-03d8-4c4c-b39e-a5078aa2a677" alt="Degree Frequency Distribution Histogram" style="width: 100%; height: 100%; object-fit: cover;" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <p><i>Directed interaction neighborhood for the target protein. Nodes are color-coded: Red (Target), Blue (Incoming), Green (Outgoing), and Purple (Bidirectional).</i></p>
    </td>
    <td width="50%" valign="top">
      <p><i>Degree frequency distribution for the sampled 200 nodes, exhibiting a typical power-law/scale-free topology.</i></p>
    </td>
  </tr>

  <tr>
    <td colspan="2" align="center" valign="top">
      <table width="60%">
        <tr>
          <td valign="top">
            <p align="center"><b>7. Asynchronous Multi-Threaded Identifier Mapper GUI</b></p>
            <img src="https://github.com/user-attachments/assets/3f43455f-f8a7-419f-96b4-2386fefafeca" alt="Developed Tkinter GUI Client" style="width: 100%; height: 100%; object-fit: cover;" />
            <p align="center"><i>The developed Tkinter GUI dynamically mapping batch UniProt IDs to standardized Gene Names via the UniProt REST API.</i></p>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>

---

## Repository Tree Structure

```text
Biomedical-PPI-Network-Graph-Analyzer/
├── dataset/                        # Source PathLinker 2018 weighted network
├── outputs/                        # Generated reports and visualizations
│   ├── adjacency_matrix_preview.txt # 20x20 binary preview matrix and verification block
│   ├── given_set_degrees_ranked.txt # Text log of stochastic protein IDs ranked by degree
│   ├── kegg_p53_signaling_pathway.png # Visual sub-graph graph of the p53 tumor pathway
│   ├── matrix_nodes_mapping.txt     # Mapping key pairing matrix indices to UniProt accessions
│   ├── P62805_connections.txt       # Upstream/Downstream sorted neighborhood text profiling
│   ├── pathway_visualization.png    # Generalized pathway enrichment network map
│   └── shortest_paths_results.txt   # Step-by-step routing logs with cumulative scores
├── graph_construction.py           # Global network building logic and hub extraction
├── kegg_pathway_analysis.py        # Enrichment analysis and KEGG REST API mapping
├── ego_network_pathway.py          # Localized ego network extraction and radius tracking
├── shortest_paths.py               # Signal tracking and acyclic route calculation
├── node_connectivity.py            # Upstream/Downstream neighborhood sorting logic
├── degree_analysis.py              # Stochastic sampling and frequency histograms
├── id_mapping.py                   # Multi-threaded Tkinter graphical user interface
├── adjacency_matrix.py             # Sparse matrix generation and scipy serialization
└── utils.py                        # Shared helper functions and error handling wrappers

```

---

## Installation and Execution Guide

### 1. Environment Initialization

Ensure your development environment has Python 3.8+ properly configured before establishing local dependencies:

```bash
# Clone the repository structure
git clone [https://github.com/YOUR_USERNAME/Biomedical-PPI-Network-Graph-Analyzer.git](https://github.com/YOUR_USERNAME/Biomedical-PPI-Network-Graph-Analyzer.git)
cd Biomedical-PPI-Network-Graph-Analyzer

# Initialize virtual isolation layer
python -m venv .venv
source .venv/bin/activate  # Windows environment: .venv\Scripts\activate

# Install optimized processing and plotting dependencies
pip install networkx matplotlib numpy scipy requests

```

### 2. Execution of Computational Models

To run the primary graph-theoretic analysis and generate structural output files:

```bash
python graph_construction.py
python shortest_paths.py
python degree_analysis.py

```

### 3. Launching the Asynchronous GUI Interface

To launch the multi-threaded desktop GUI for automated identifier mapping:

```bash
python id_mapping.py

```

---

## Academic Team and Project Contributions

This project was developed under the academic supervision of Dr. Ibrahim Youssef, Department of Systems and Biomedical Engineering, Cairo University.

### Tasks Assignment Matrix

| Analysis Point / Task | Assigned Lead Investigator |
| :--- | :--- |
| **Single Protein Neighborhood Extraction** | Basma Mohamed |
| **Shortest Path Signal Tracking** | Rehab Marzouk |
| **Top 30 Hub Proteins Extraction and Visualization** | Salma Ali |
| **Degree Distribution and Hub Ranking** | Lyan Ahmed (You) |


### Joint Collaborative Operations

All team members contributed equally to the development of the Multi-threaded ID Conversion GUI, Unweighted Adjacency Matrix Conversion, Ego Network Extraction, Pathway Enrichment Analysis via KEGG API, Dataset Preparation, and Final Report Drafting.

---

## References

* **[1] PathLinker Algorithm:** A. Ritz, et al., "[PathLinker: multiple routing of pathways from diverse signaling networks](https://doi.org/10.1038/npjsba.2016.2)," *npj Systems Biology and Applications*, vol. 2, no. 1, pp. 1-10, 2016.
* **[2] NetworkX Framework:** A. A. Hagberg, D. A. Schult, and P. J. Swart, "[Exploring network structure, dynamics, and function using NetworkX](https://networkx.org/)," in *Proceedings of the 7th Python in Science Conference*, 2008, pp. 11-15.
* **[3] KEGG Integration Resource:** M. Kanehisa and S. Goto, "[KEGG: kyoto encyclopedia of genes and genomes](https://doi.org/10.1093/nar/28.1.27)," *Nucleic Acids Research*, vol. 28, no. 1, pp. 27-30, 2000.
