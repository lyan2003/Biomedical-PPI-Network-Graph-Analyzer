import os
import networkx as nx
import matplotlib.pyplot as plt
from utils import load_ppi_graph


def main():
    """
    Load the Protein-Protein Interaction (PPI) graph,
    sub-sample it to extract a specific biological pathway,
    and visualize it showing interaction confidence.
    """
    print("⏳ Loading the PPI Graph...")
    G = load_ppi_graph()

    if G is None:
        return

    print(f"Total Nodes in dataset: {G.number_of_nodes():,}")
    print(f"Total Edges in dataset: {G.number_of_edges():,}")

    # ==========================================
    # SUB-SAMPLING TO ONE PATHWAY
    # ==========================================
    # We choose a target protein to extract its signaling pathway
    # P04637 is the famous p53 tumor suppressor protein
    target_protein = "P04637"
    print(f"Extracting the signaling pathway for {target_protein}...")

    # Create a sub-graph (Pathway) by getting the protein and its neighbors up to distance 2
    pathway_graph = nx.ego_graph(G, target_protein, radius=2)

    # If the pathway is still too dense, we take the top 40 nodes within this specific pathway
    if pathway_graph.number_of_nodes() > 40:
        top_nodes = sorted(pathway_graph.degree(), key=lambda x: x[1], reverse=True)[:40]
        pathway_graph = pathway_graph.subgraph([n for n, _ in top_nodes]).copy()

    print(f"Pathway extracted! Nodes: {pathway_graph.number_of_nodes()}, Edges: {pathway_graph.number_of_edges()}")

    # ==========================================
    # VISUALIZATION
    # ==========================================
    plt.figure(figsize=(16, 12))

    pos = nx.spring_layout(pathway_graph, seed=42, k=1.5)

    edges = list(pathway_graph.edges(data=True))
    weights = [data["weight"] for _, _, data in edges]

    # Draw all nodes in the pathway
    nx.draw_networkx_nodes(
        pathway_graph, pos, node_size=2500, node_color="steelblue", alpha=0.9
    )

    # Highlight the main protein of the pathway in Red
    if target_protein in pos:
        nx.draw_networkx_nodes(
            pathway_graph, pos, nodelist=[target_protein], node_size=3200, node_color="crimson", alpha=1.0
        )

    # Draw node labels
    nx.draw_networkx_labels(
        pathway_graph, pos, font_size=10, font_weight="bold", font_color="white"
    )

    # Draw edges with color mapping
    nx.draw_networkx_edges(
        pathway_graph, pos, edge_color=weights, edge_cmap=plt.cm.YlOrRd,
        edge_vmin=min(weights), edge_vmax=max(weights), arrows=True,
        arrowsize=15, width=1.5, alpha=0.7, connectionstyle="arc3,rad=0.1"
    )

    # Color bar
    sm = plt.cm.ScalarMappable(
        cmap=plt.cm.YlOrRd, norm=plt.Normalize(vmin=min(weights), vmax=max(weights))
    )
    sm.set_array([])
    plt.colorbar(sm, ax=plt.gca(), label="Interaction Confidence", shrink=0.8)

    plt.title(f"Biological Network – {target_protein} Signaling Pathway", fontsize=18, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()

    # Save to outputs folder
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)
    plt.savefig(os.path.join(output_dir, "pathway_visualization.png"), dpi=300)

    plt.show()


if __name__ == "__main__":
    main()