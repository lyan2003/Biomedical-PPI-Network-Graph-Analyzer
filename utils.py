import os
import pandas as pd
import networkx as nx


def load_ppi_graph(
    file_path="dataset/PathLinker_2018_human-ppi-weighted-cap0_75.txt"
):
    """
    Load a Protein-Protein Interaction (PPI) dataset
    and construct a directed weighted graph.

    Parameters:
        file_path (str):
            Path to the PPI dataset file.

    Returns:
        networkx.DiGraph:
            Directed graph containing protein interactions.
            Returns None if the dataset file is missing.
    """

    # Check whether the dataset file exists
    if not os.path.exists(file_path):
        print(f"Error: Dataset not found at {file_path}")
        return None

    print(f"Loading data from {file_path} and constructing graph...")

    # Read the dataset into a pandas DataFrame
    df = pd.read_csv(
        file_path,
        sep="\t",
        comment="#",
        header=None,
        names=[
            "tail",
            "head",
            "weight",
            "method"
        ]
    )

    # Compute edge cost based on interaction confidence
    # Higher confidence -> lower traversal cost
    df["cost"] = 1.0 - df["weight"]

    # Construct a directed graph from the DataFrame
    G = nx.from_pandas_edgelist(
        df,
        source="tail",
        target="head",
        edge_attr=[
            "weight",
            "method",
            "cost"
        ],
        create_using=nx.DiGraph()
    )

    # Return the constructed graph
    return G