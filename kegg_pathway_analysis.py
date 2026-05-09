import os
import requests
import networkx as nx
import matplotlib.pyplot as plt
from utils import load_ppi_graph


def get_famous_pathways():
    """
    Return a dictionary of well-known KEGG signaling
    and cancer-related pathways.
    """

    return {
        "hsa04115": "p53 signaling pathway",
        "hsa04010": "MAPK signaling pathway",
        "hsa04151": "PI3K-Akt signaling pathway",
        "hsa05200": "Pathways in cancer",
        "hsa04110": "Cell cycle"
    }


def get_hsa_to_uniprot_mapping():
    """
    Fetch a complete mapping between KEGG Human Gene IDs
    and UniProt protein IDs.

    Returns:
        dict:
            Dictionary mapping KEGG hsa IDs to UniProt IDs.
    """

    print(
        "Fetching Gene-to-UniProt dictionary from KEGG..."
    )

    url = "https://rest.kegg.jp/conv/uniprot/hsa"

    response = requests.get(url)

    mapping = {}

    # Process response if request succeeds
    if response.status_code == 200:

        lines = response.text.strip().split("\n")

        for line in lines:

            if "\t" in line:

                hsa_id, up_id = line.split("\t")

                # Convert:
                # hsa:7157 -> P04637
                mapping[hsa_id] = up_id.replace("up:", "")

    return mapping


def get_pathway_proteins(pathway_id, hsa_to_uniprot):
    """
    Retrieve pathway proteins from KEGG
    and translate them into UniProt IDs.

    Parameters:
        pathway_id (str):
            KEGG pathway ID.

        hsa_to_uniprot (dict):
            Mapping dictionary between KEGG genes
            and UniProt IDs.

    Returns:
        list:
            List of UniProt protein IDs.
    """

    url = f"https://rest.kegg.jp/link/hsa/{pathway_id}"

    response = requests.get(url)

    uniprot_ids = []

    # Process response if request succeeds
    if response.status_code == 200:

        lines = response.text.strip().split("\n")

        for line in lines:

            if "\t" in line:

                # Extract KEGG gene ID
                hsa_id = line.split("\t")[1]

                # Translate KEGG ID to UniProt ID
                if hsa_id in hsa_to_uniprot:
                    uniprot_ids.append(
                        hsa_to_uniprot[hsa_id]
                    )

    return uniprot_ids


def main():
    """
    Identify the KEGG signaling pathway with
    the highest overlap in the user's PPI dataset
    and visualize its protein interaction network.
    """

    # Load the PPI graph
    G = load_ppi_graph()

    # Exit if graph loading fails
    if G is None:
        return

    # Convert graph nodes into a set for faster lookup
    my_proteins = set(G.nodes())

    # ----------------------------------------
    # Fetch KEGG-to-UniProt Mapping
    # ----------------------------------------

    hsa_to_uniprot = get_hsa_to_uniprot_mapping()

    # Validate mapping retrieval
    if not hsa_to_uniprot:

        print(
            "Failed to fetch mapping from KEGG. "
            "Check your internet connection."
        )

        return

    # Retrieve target pathways
    target_pathways = get_famous_pathways()

    # Variables to track best pathway match
    best_pathway = None
    max_coverage = 0
    best_proteins_found = []

    print(
        "\nAnalyzing Specific Signaling "
        "Pathways in your Dataset..."
    )

    print("-" * 65)

    # ----------------------------------------
    # Analyze Each KEGG Pathway
    # ----------------------------------------

    for pid, pathway_name in target_pathways.items():

        # Retrieve proteins associated with pathway
        kegg_proteins = get_pathway_proteins(
            pid,
            hsa_to_uniprot
        )

        # Handle missing pathway data
        if not kegg_proteins:

            print(
                f"Path: {pathway_name:<28} | "
                f"No proteins found or API error"
            )

            continue

        # Determine proteins existing in user's graph
        found_proteins = [
            protein
            for protein in kegg_proteins
            if protein in my_proteins
        ]

        # Calculate pathway coverage percentage
        coverage = (
            len(found_proteins)
            / len(kegg_proteins)
        ) * 100

        print(
            f"Path: {pathway_name:<28} | "
            f"Coverage: {coverage:>5.1f}% "
            f"({len(found_proteins):>3}/"
            f"{len(kegg_proteins):>3} proteins)"
        )

        # Track the best matching pathway
        if (
            coverage > max_coverage
            and len(found_proteins) > 10
        ):
            max_coverage = coverage

            best_pathway = (
                pid,
                pathway_name
            )

            best_proteins_found = found_proteins

    # ----------------------------------------
    # Validate Final Pathway Selection
    # ----------------------------------------

    if not best_pathway:

        print(
            "No significant pathway overlap found."
        )

        return

    print("-" * 65)

    print(
        f"Winner: {best_pathway[1]} "
        f"with {max_coverage:.1f}% coverage!"
    )

    print(
        "Visualizing the connected network "
        "for this pathway..."
    )

    # ----------------------------------------
    # Build Pathway Subgraph
    # ----------------------------------------

    subG = G.subgraph(
        best_proteins_found
    ).copy()

    # Remove isolated proteins
    isolates = list(nx.isolates(subG))

    subG.remove_nodes_from(isolates)

    # ----------------------------------------
    # Network Visualization
    # ----------------------------------------

    plt.figure(figsize=(14, 12))

    # Generate node positions
    pos = nx.spring_layout(
        subG,
        seed=42,
        k=1.5
    )

    # Draw graph nodes
    nx.draw_networkx_nodes(
        subG,
        pos,
        node_size=1200,
        node_color="#ff9999",
        edgecolors="darkred"
    )

    # Draw node labels
    nx.draw_networkx_labels(
        subG,
        pos,
        font_size=8,
        font_weight="bold"
    )

    # Draw graph edges
    nx.draw_networkx_edges(
        subG,
        pos,
        alpha=0.5,
        edge_color="gray",
        width=1.5
    )

    # Add plot title
    plt.title(
        f"KEGG Pathway: {best_pathway[1]}\n"
        f"(Found {subG.number_of_nodes()} "
        f"interconnected proteins in your dataset)",
        fontsize=16,
        fontweight="bold"
    )

    # Hide axes
    plt.axis("off")

    # Improve spacing
    plt.tight_layout()

    # ----------------------------------------
    # Save Visualization
    # ----------------------------------------

    os.makedirs("outputs", exist_ok=True)

    safe_name = best_pathway[1].replace(" ", "_")

    output_path = (
        f"outputs/kegg_{safe_name}.png"
    )

    plt.savefig(
        output_path,
        dpi=300
    )

    # Display the network figure
    plt.show()


if __name__ == "__main__":
    main()