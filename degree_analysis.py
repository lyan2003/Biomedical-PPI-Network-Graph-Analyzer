import os
import random
import matplotlib.pyplot as plt
from utils import load_ppi_graph


def main():
    """
    Analyze the degree distribution of a randomly selected
    subset of proteins from the Protein-Protein Interaction (PPI) graph.
    """

    # Create output directory if it does not exist
    output_dir = "outputs"
    os.makedirs(output_dir, exist_ok=True)

    # Load the PPI graph
    G = load_ppi_graph()

    # Exit if graph loading fails
    if G is None:
        return

    # Retrieve all protein nodes from the graph
    all_nodes = list(G.nodes())

    # Randomly select a subset of 200 proteins
    given_set = random.sample(all_nodes, 200)

    # Calculate node degrees for the selected proteins
    set_degrees = {
        protein: G.degree(protein)
        for protein in given_set
    }

    # Sort proteins by degree in descending order
    sorted_proteins = sorted(
        set_degrees.items(),
        key=lambda x: x[1],
        reverse=True
    )

    # Define output file path
    rank_file = os.path.join(
        output_dir,
        "given_set_degrees_ranked.txt"
    )

    # Export ranking results to a formatted text file
    with open(rank_file, "w", encoding="utf-8") as file:

        # Report header
        file.write("=" * 55 + "\n")
        file.write(f"{'PROTEIN DEGREE RANKING REPORT':^55}\n")
        file.write("=" * 55 + "\n")

        file.write(
            f"Total Proteins Analyzed : {len(given_set)}\n"
        )

        file.write("-" * 55 + "\n")

        # Column titles
        file.write(
            f"{'Rank':<6} | "
            f"{'Protein ID':<15} | "
            f"{'Degree (Connections)':<20}\n"
        )

        file.write("-" * 55 + "\n")

        # Write ranked protein data
        for rank, (protein, degree) in enumerate(
            sorted_proteins,
            start=1
        ):
            file.write(
                f"{rank:<6} | "
                f"{protein:<15} | "
                f"{degree:<20}\n"
            )

        # Report footer
        file.write("-" * 55 + "\n")
        file.write(f"{'End of Report':^55}\n")
        file.write("=" * 55 + "\n")

    # Display success message
    print(f"Ranking saved to: {rank_file}")

    # -----------------------------------
    # Degree Distribution Visualization
    # -----------------------------------

    # Create histogram figure
    plt.figure(figsize=(12, 6))

    # Extract degree values
    degrees_list = list(set_degrees.values())

    # Generate histogram
    counts, bins, patches = plt.hist(
        degrees_list,
        bins=20,
        color="mediumpurple",
        edgecolor="black"
    )

    # Set x-axis ticks to histogram bin edges
    plt.xticks(
        [int(b) for b in bins],
        rotation=45
    )

    # Add plot title and labels
    plt.title(
        "Degree Distribution (Given Set)",
        fontsize=16,
        fontweight="bold"
    )

    plt.xlabel(
        "Degree",
        fontsize=12
    )

    plt.ylabel(
        "Frequency",
        fontsize=12
    )

    # Add horizontal grid lines
    plt.grid(
        axis="y",
        linestyle="--",
        alpha=0.7
    )

    # Improve layout spacing
    plt.tight_layout()

    # Display the histogram
    plt.show()


if __name__ == "__main__":
    main()