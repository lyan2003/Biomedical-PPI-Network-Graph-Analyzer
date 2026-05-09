import os
import networkx as nx
import matplotlib.pyplot as plt
from utils import load_ppi_graph


def find_and_visualize_shortest_paths(G, source_node, target_node, output_filename):
    """
    Finds the shortest acyclic paths between two proteins,
    saves the details (scores and weights) to a text file,
    and visualizes the resulting sub-network.
    """

    # 1. Check if both nodes exist in the graph
    if source_node not in G or target_node not in G:
        print(f"Error: Either '{source_node}' or '{target_node}' is not in the graph.")
        return

    # 2. Find all shortest paths
    try:
        # nx.all_shortest_paths returns all paths with the minimum number of edges
        # By nature, these are acyclic paths
        paths = list(nx.all_shortest_paths(G, source=source_node, target=target_node))
    except nx.NetworkXNoPath:
        print(f"No path exists between '{source_node}' and '{target_node}'.")
        return

    # Set to keep track of all unique nodes involved in the paths for visualization
    nodes_in_paths = set()

    # 3. Write path details to the output text file
    with open(output_filename, 'w') as f:
        f.write(f"Shortest paths between '{source_node}' and '{target_node}':\n")
        f.write("=" * 60 + "\n")

        for idx, path in enumerate(paths, start=1):
            f.write(f"\nPath {idx}: {' -> '.join(path)}\n")

            total_path_score = 0.0
            f.write("Interaction Weights:\n")

            # Iterate through consecutive nodes in the path to get edge weights
            for i in range(len(path) - 1):
                u = path[i]
                v = path[i + 1]

                # Retrieve the weight of the interaction (default to 0 if missing)
                weight = G[u][v].get('weight', 0.0)
                total_path_score += weight

                f.write(f"  {u} -> {v} : {weight:.4f}\n")

                # Add nodes to our set for the subgraph
                nodes_in_paths.add(u)
                nodes_in_paths.add(v)

            f.write(f"Total Path Score (Sum of weights) = {total_path_score:.4f}\n")
            f.write("-" * 60 + "\n")

    print(f"Successfully saved path details to '{output_filename}'")

    # 4. Visualize the sub-network formed by these shortest paths
    print("Drawing the shortest paths sub-network...")

    # Create a subgraph containing only the nodes in the shortest paths
    subG = G.subgraph(nodes_in_paths).copy()

    plt.figure(figsize=(10, 8))

    # Generate node positions using spring layout
    pos = nx.spring_layout(subG, seed=42, k=1.5)

    # Extract edge weights for color mapping (similar to your Part 1)
    edges = list(subG.edges(data=True))
    weights = [data.get("weight", 0.5) for _, _, data in edges]

    # Draw nodes
    nx.draw_networkx_nodes(
        subG,
        pos,
        node_color="lightgreen",
        node_size=1500,
        edgecolors="black"
    )

    # Draw labels
    nx.draw_networkx_labels(
        subG,
        pos,
        font_size=10,
        font_weight="bold"
    )

    # Draw edges with colors based on confidence
    if weights:
        nx.draw_networkx_edges(
            subG,
            pos,
            edge_color=weights,
            edge_cmap=plt.cm.YlOrRd,
            arrows=True,
            arrowsize=20,
            width=2.0,
            connectionstyle="arc3,rad=0.1"
        )

        # Add edge labels (displaying the weight on the arrows)
        edge_labels = {(u, v): f"{d.get('weight', 0):.2f}" for u, v, d in subG.edges(data=True)}
        nx.draw_networkx_edge_labels(
            subG,
            pos,
            edge_labels=edge_labels,
            font_size=8,
            font_color="darkred"
        )

    plt.title(f"Shortest Path(s) from {source_node} to {target_node}", fontsize=14, fontweight="bold")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def main():
    """
    Main function to execute Part 2: Shortest Path Analysis.
    """
    # Load the graph using the utility function from Part 1
    G = load_ppi_graph()

    # Exit if graph loading fails
    if G is None:
        return

    # Define the source and target proteins
    # Note: Replace these with actual UniProt IDs from your dataset to test!
    # Example IDs: 'P01112' (HRAS), 'P04049' (RAF1) etc.
    SOURCE_PROTEIN = "O15530"  # Replace with a valid ID from your text file
    TARGET_PROTEIN = "P42336"  # Replace with a valid ID from your text file
    OUTPUT_FILE = "outputs/shortest_paths_results.txt"

    # Run the analysis
    find_and_visualize_shortest_paths(G, SOURCE_PROTEIN, TARGET_PROTEIN, OUTPUT_FILE)


if __name__ == "__main__":
    main()