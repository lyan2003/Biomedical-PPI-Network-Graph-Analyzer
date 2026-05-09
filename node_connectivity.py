import os
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from utils import load_ppi_graph


def main():
    """
    Analyze and visualize the interaction network
    of a target protein within a Protein-Protein
    Interaction (PPI) graph.
    """

    # Create output directory if it does not already exist
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # Load the PPI graph
    G = load_ppi_graph()

    # Exit if graph loading fails
    if G is None:
        return

    # Define the target protein using its UniProt ID
    target_protein = "P62805"

    # Check whether the target protein exists in the graph
    if target_protein not in G:
        print(f"Error: Protein {target_protein} not found.")
        return

    # Calculate graph degree metrics
    protein_degree = G.degree[target_protein]
    in_degree = G.in_degree[target_protein]
    out_degree = G.out_degree[target_protein]

    # Define output file path
    output_filename = os.path.join(
        output_dir,
        f"{target_protein}_connections.txt"
    )

    # Export protein interaction analysis to a text file
    with open(output_filename, "w", encoding="utf-8") as file:

        # Write general protein statistics
        file.write(f"--- Analysis for Protein {target_protein} ---\n")
        file.write(f"Total Degree : {protein_degree}\n")
        file.write(f"In-Degree    : {in_degree}  (Incoming signals)\n")
        file.write(f"Out-Degree   : {out_degree}  (Outgoing signals)\n")
        file.write("=" * 50 + "\n\n")

        # Write outgoing interactions
        file.write("[Connected to (Outgoing Interactions)]\n")

        for source, target, data in G.out_edges(target_protein, data=True):
            weight = data["weight"]
            file.write(f"  ➢ {target:<10} | Weight: {weight:.6f}\n")

        file.write("\n")

        # Write incoming interactions
        file.write("[Connected from (Incoming Interactions)]\n")

        for source, target, data in G.in_edges(target_protein, data=True):
            weight = data["weight"]
            file.write(f"  ➢ {source:<10} | Weight: {weight:.6f}\n")

    # Print summary results to the console
    print("-" * 60)
    print(f"Analysis Complete for Protein: {target_protein}")
    print(f"Total Degree: {protein_degree}")
    print(f"  ➔ In-Degree : {in_degree}")
    print(f"  ➔ Out-Degree: {out_degree}")
    print(f"Results successfully saved to: {output_filename}")
    print("-" * 60)

    # -------------------------------
    # Network Visualization Section
    # -------------------------------

    # Retrieve incoming and outgoing neighboring proteins
    in_neighbors = set(G.predecessors(target_protein))
    out_neighbors = set(G.successors(target_protein))

    # Combine all neighboring nodes
    all_neighbors = in_neighbors.union(out_neighbors)

    # Create a subgraph containing the target protein and neighbors
    nodes_to_draw = list(all_neighbors) + [target_protein]
    subG = G.subgraph(nodes_to_draw)

    # Define node colors and sizes
    node_colors = []
    node_sizes = []

    for node in subG.nodes():

        # Target protein node
        if node == target_protein:
            node_colors.append("#E74C3C")   # Red
            node_sizes.append(1000)

        # Bidirectional interactions
        elif node in in_neighbors and node in out_neighbors:
            node_colors.append("#9B59B6")   # Purple
            node_sizes.append(150)

        # Incoming-only interactions
        elif node in in_neighbors:
            node_colors.append("#3498DB")   # Blue
            node_sizes.append(150)

        # Outgoing-only interactions
        else:
            node_colors.append("#2ECC71")   # Green
            node_sizes.append(150)

    # Create visualization figure
    plt.figure(figsize=(14, 14))

    # Generate node positions using spring layout
    pos = nx.spring_layout(subG, k=0.15, seed=42)

    # Draw graph edges
    nx.draw_networkx_edges(
        subG,
        pos,
        alpha=0.15,
        edge_color="gray",
        arrows=True,
        arrowsize=8
    )

    # Draw graph nodes
    nx.draw_networkx_nodes(
        subG,
        pos,
        node_color=node_colors,
        node_size=node_sizes,
        edgecolors="white"
    )

    # Display label only for the target protein
    labels = {target_protein: target_protein}

    nx.draw_networkx_labels(
        subG,
        pos,
        labels,
        font_size=12,
        font_color="white",
        font_weight="bold"
    )

    # Create legend elements
    red_patch = mpatches.Patch(
        color="#E74C3C",
        label=f"Target ({target_protein})"
    )

    purple_patch = mpatches.Patch(
        color="#9B59B6",
        label="Bidirectional Interaction"
    )

    blue_patch = mpatches.Patch(
        color="#3498DB",
        label="Incoming (Signal Source)"
    )

    green_patch = mpatches.Patch(
        color="#2ECC71",
        label="Outgoing (Signal Target)"
    )

    # Display legend
    plt.legend(
        handles=[
            red_patch,
            purple_patch,
            blue_patch,
            green_patch
        ],
        loc="upper right",
        fontsize=12,
        framealpha=0.9
    )

    # Add plot title
    plt.title(
        f"Interaction Network for Protein {target_protein}",
        fontsize=18,
        fontweight="bold"
    )

    # Hide plot axes
    plt.axis("off")

    # Improve layout spacing
    plt.tight_layout()

    # Display the graph
    plt.show()


if __name__ == "__main__":
    main()