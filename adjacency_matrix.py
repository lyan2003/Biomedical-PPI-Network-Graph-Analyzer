import os
import networkx as nx
import numpy as np
from utils import load_ppi_graph


def main():
    """
    Convert a Protein-Protein Interaction (PPI) graph
    into an unweighted adjacency matrix and export
    matrix previews and node mappings to text files.
    """

    # Create output directory if it does not exist
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # Load the original PPI graph
    print("Loading the original PPI Graph...")

    G = load_ppi_graph()

    # Exit if graph loading fails
    if G is None:
        return

    # ----------------------------------------
    # Convert Graph to Adjacency Matrix
    # ----------------------------------------

    print("Converting to Unweighted Adjacency Matrix (Sparse Format)...")

    # Retrieve all graph nodes
    nodes = list(G.nodes())

    # Create an unweighted adjacency matrix
    # weight=None ensures all edges are represented as 1
    adj_matrix_sparse = nx.to_scipy_sparse_array(
        G,
        nodelist=nodes,
        weight=None
    )

    # ----------------------------------------
    # Define Output Files
    # ----------------------------------------

    output_matrix_file = os.path.join(
        output_dir,
        "adjacency_matrix_preview.txt"
    )

    output_nodes_file = os.path.join(
        output_dir,
        "matrix_nodes_mapping.txt"
    )

    # ----------------------------------------
    # Save Adjacency Matrix Preview
    # ----------------------------------------

    with open(output_matrix_file, "w", encoding="utf-8") as f:

        # Write report header
        f.write("=" * 60 + "\n")
        f.write(f"{'UNWEIGHTED ADJACENCY MATRIX PREVIEW':^60}\n")
        f.write("=" * 60 + "\n")

        f.write(
            f"Total Graph Size: "
            f"{adj_matrix_sparse.shape[0]} nodes x "
            f"{adj_matrix_sparse.shape[1]} nodes\n"
        )

        f.write(
            "Note: 1 indicates an interaction, "
            "0 indicates no interaction.\n"
        )

        f.write("-" * 60 + "\n\n")

        # Limit preview size to avoid extremely large output
        preview_limit = min(20, len(nodes))

        f.write(
            f"Showing a dense preview for the first "
            f"{preview_limit}x{preview_limit} proteins:\n\n"
        )

        # Convert sparse preview to dense array
        dense_preview = adj_matrix_sparse[
            :preview_limit,
            :preview_limit
        ].toarray()

        # Write matrix rows in readable square format
        for row in dense_preview:
            f.write(
                "  ".join(str(int(value)) for value in row)
                + "\n"
            )

    # ----------------------------------------
    # Save Node-to-Index Mapping
    # ----------------------------------------

    with open(output_nodes_file, "w", encoding="utf-8") as f:

        # Write mapping header
        f.write("=" * 40 + "\n")
        f.write(f"{'NODE INDEX MAPPING':^40}\n")
        f.write("=" * 40 + "\n")

        # Write node index mapping
        for index, node in enumerate(nodes):
            f.write(
                f"Index {index:<5} ➔ Protein ID: {node}\n"
            )

    # ----------------------------------------
    # Display Success Message
    # ----------------------------------------

    print("\n" + "=" * 60)

    print("Unweighted Adjacency Matrix created successfully!")

    print(
        f"Matrix Dimensions: "
        f"{adj_matrix_sparse.shape[0]} x "
        f"{adj_matrix_sparse.shape[1]}"
    )

    print(f"Matrix preview saved to: {output_matrix_file}")

    print(
        f"Node-to-Index mapping saved to: "
        f"{output_nodes_file}"
    )

    print("=" * 60)


if __name__ == "__main__":
    main()