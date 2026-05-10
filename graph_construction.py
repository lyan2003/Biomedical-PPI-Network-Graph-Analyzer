import os
import networkx as nx
import matplotlib.pyplot as plt
from utils import load_ppi_graph


def main():
    """
    Load the Protein-Protein Interaction (PPI) graph,
    visualize the top 30 most connected proteins,
    and display interaction confidence using edge colors.
    """

    # Load the graph from the utility function
    G = load_ppi_graph()

    # Exit if graph loading fails
    if G is None:
        return

    # Print basic graph statistics
    print(f"Nodes: {G.number_of_nodes():,}")
    print(f"Edges: {G.number_of_edges():,}")

    print("Drawing top 30 proteins...")

    # Select the top 30 nodes with the highest degree (most connected proteins)
    top_nodes = sorted(G.degree(), key=lambda x: x[1], reverse=True)[:30]
    top_node_ids = [node for node, _ in top_nodes]

    # Create a subgraph containing only the selected nodes
    subG = G.subgraph(top_node_ids).copy()

    # Create a large figure for better readability
    plt.figure(figsize=(16, 12))

    # Generate node positions using spring layout
    # Higher k value increases spacing between nodes
    pos = nx.spring_layout(subG, seed=42, k=1.5)

    # Extract edge data and interaction weights
    edges = list(subG.edges(data=True))
    weights = [data["weight"] for _, _, data in edges]

    # Draw graph nodes
    nx.draw_networkx_nodes(
        subG,
        pos,
        node_size=2500,
        node_color="steelblue",
        alpha=0.9
    )

    # Draw node labels
    nx.draw_networkx_labels(
        subG,
        pos,
        font_size=11,
        font_weight="bold",
        font_color="white"
    )

    # Draw edges with color mapping based on interaction confidence
    nx.draw_networkx_edges(
        subG,
        pos,
        edge_color=weights,
        edge_cmap=plt.cm.YlOrRd,
        edge_vmin=min(weights),
        edge_vmax=max(weights),
        arrows=True,
        arrowsize=15,
        width=1.5,
        alpha=0.7,
        connectionstyle="arc3,rad=0.1"
    )

    # Create a color bar to indicate interaction confidence values
    sm = plt.cm.ScalarMappable(
        cmap=plt.cm.YlOrRd,
        norm=plt.Normalize(vmin=min(weights), vmax=max(weights))
    )

    sm.set_array([])

    plt.colorbar(
        sm,
        ax=plt.gca(),
        label="Interaction Confidence",
        shrink=0.8
    )

    # Add plot title
    plt.title(
        "Human PPI Network – Top 30 Proteins",
        fontsize=18,
        fontweight="bold"
    )

    # Hide axes
    plt.axis("off")

    # Optimize layout spacing
    plt.tight_layout()
    
    # 1. Create the 'outputs' directory if it doesn't already exist
    os.makedirs("outputs", exist_ok=True)
    
    # 2. Define the path and save the figure (high resolution dpi=300)
    output_path = os.path.join("outputs", "top_30_hubs.png")
    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    # Display the graph
    plt.show()


if __name__ == "__main__":
    main()