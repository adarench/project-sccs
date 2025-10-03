"""
Stretch 2 Analysis: Real-world SCC Analysis on SNAP Slashdot Dataset

This script downloads and analyzes the Slashdot social network dataset
to find strongly connected components using our find_sccs implementation.
"""

import os
import urllib.request
from collections import defaultdict
from scc import find_sccs


def download_dataset(url, filename):
    """Download the dataset if it doesn't exist locally."""
    if os.path.exists(filename):
        print(f"Dataset already exists: {filename}")
        return

    print(f"Downloading dataset from {url}...")
    try:
        urllib.request.urlretrieve(url, filename)
        print(f"Downloaded to {filename}")
    except Exception as e:
        print(f"Error downloading dataset: {e}")
        print("Please download manually from https://snap.stanford.edu/data/soc-Slashdot0902.html")
        raise


def parse_edge_list(filename):
    """
    Parse edge list file into adjacency dictionary format.

    File format: "u v" per line (directed edge from u to v)
    Ignore lines starting with "#"

    Returns: dict[str, list[str]] where each node maps to list of neighbors
    """
    print(f"Parsing edge list from {filename}...")

    edges = []
    nodes = set()

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()

            # Ignore comment lines
            if line.startswith('#') or not line:
                continue

            # Parse edge
            parts = line.split()
            if len(parts) >= 2:
                u, v = parts[0], parts[1]
                edges.append((u, v))
                nodes.add(u)
                nodes.add(v)

    # Build adjacency dictionary
    # Ensure every node appears as a key, even if no outgoing edges
    graph = {node: [] for node in nodes}

    for u, v in edges:
        graph[u].append(v)

    print(f"Parsed {len(nodes)} nodes and {len(edges)} edges")
    return graph


def analyze_sccs(sccs):
    """
    Analyze SCC distribution and return statistics.

    Returns: dict with statistics about the SCCs
    """
    num_sccs = len(sccs)
    largest_scc_size = max(len(scc) for scc in sccs) if sccs else 0

    # Distribution by size
    size_distribution = defaultdict(int)
    for scc in sccs:
        size = len(scc)
        size_distribution[size] += 1

    # Group into buckets for summary
    size_1 = size_distribution.get(1, 0)
    size_2_to_10 = sum(size_distribution[s] for s in range(2, 11))
    size_11_to_100 = sum(size_distribution[s] for s in range(11, 101))
    size_over_100 = sum(size_distribution[s] for s in range(101, largest_scc_size + 1))

    stats = {
        'num_sccs': num_sccs,
        'largest_scc_size': largest_scc_size,
        'size_1': size_1,
        'size_2_to_10': size_2_to_10,
        'size_11_to_100': size_11_to_100,
        'size_over_100': size_over_100,
        'size_distribution': dict(size_distribution)
    }

    return stats


def print_statistics(graph, sccs, stats):
    """Print statistics to console."""
    num_nodes = len(graph)
    num_edges = sum(len(neighbors) for neighbors in graph.values())

    print("\n" + "="*60)
    print("STRETCH 2 ANALYSIS - SLASHDOT DATASET")
    print("="*60)
    print(f"\nGraph Statistics:")
    print(f"  Number of nodes (|V|): {num_nodes:,}")
    print(f"  Number of edges (|E|): {num_edges:,}")

    print(f"\nStrongly Connected Components:")
    print(f"  Total number of SCCs: {stats['num_sccs']:,}")
    print(f"  Size of largest SCC: {stats['largest_scc_size']:,}")

    print(f"\nSCC Size Distribution:")
    print(f"  Size 1 (isolated nodes): {stats['size_1']:,} SCCs")
    print(f"  Size 2-10: {stats['size_2_to_10']:,} SCCs")
    print(f"  Size 11-100: {stats['size_11_to_100']:,} SCCs")
    print(f"  Size >100: {stats['size_over_100']:,} SCCs")

    # Show top 10 largest SCCs
    scc_sizes = sorted([len(scc) for scc in sccs], reverse=True)
    print(f"\nTop 10 Largest SCC Sizes:")
    for i, size in enumerate(scc_sizes[:10], 1):
        print(f"  {i}. {size:,} nodes")

    print("="*60 + "\n")


def save_results(graph, sccs, stats, filename):
    """Save results to text file."""
    num_nodes = len(graph)
    num_edges = sum(len(neighbors) for neighbors in graph.values())

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with open(filename, 'w') as f:
        f.write("="*60 + "\n")
        f.write("STRETCH 2 ANALYSIS - SLASHDOT DATASET\n")
        f.write("="*60 + "\n\n")

        f.write("Graph Statistics:\n")
        f.write(f"  Number of nodes (|V|): {num_nodes:,}\n")
        f.write(f"  Number of edges (|E|): {num_edges:,}\n")

        f.write("\nStrongly Connected Components:\n")
        f.write(f"  Total number of SCCs: {stats['num_sccs']:,}\n")
        f.write(f"  Size of largest SCC: {stats['largest_scc_size']:,}\n")

        f.write("\nSCC Size Distribution:\n")
        f.write(f"  Size 1 (isolated nodes): {stats['size_1']:,} SCCs\n")
        f.write(f"  Size 2-10: {stats['size_2_to_10']:,} SCCs\n")
        f.write(f"  Size 11-100: {stats['size_11_to_100']:,} SCCs\n")
        f.write(f"  Size >100: {stats['size_over_100']:,} SCCs\n")

        # Show top 10 largest SCCs
        scc_sizes = sorted([len(scc) for scc in sccs], reverse=True)
        f.write("\nTop 10 Largest SCC Sizes:\n")
        for i, size in enumerate(scc_sizes[:10], 1):
            f.write(f"  {i}. {size:,} nodes\n")

        f.write("\n" + "="*60 + "\n")

    print(f"Results saved to {filename}")


def main():
    # Dataset URL and filename
    dataset_url = "https://snap.stanford.edu/data/soc-Slashdot0902.txt.gz"
    dataset_file = "slashdot_edges.txt"

    # Note: The actual file is gzipped, so we'll check for the uncompressed version
    # Users may need to download and extract manually
    if not os.path.exists(dataset_file):
        print(f"Dataset file '{dataset_file}' not found.")
        print("Please download the dataset from:")
        print("https://snap.stanford.edu/data/soc-Slashdot0902.html")
        print("Extract the .gz file and save as 'slashdot_edges.txt' in the current directory.")
        return

    # Parse the edge list
    graph = parse_edge_list(dataset_file)

    # Run SCC analysis
    print("\nRunning SCC analysis...")
    sccs = find_sccs(graph)
    print(f"Found {len(sccs)} strongly connected components")

    # Analyze results
    stats = analyze_sccs(sccs)

    # Print and save results
    print_statistics(graph, sccs, stats)
    save_results(graph, sccs, stats, '_analysis/stretch2_results.txt')


if __name__ == '__main__':
    main()
