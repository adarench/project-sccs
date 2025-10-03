import random
import sys
from time import time

GRAPH = dict[str, list[str]]
sys.setrecursionlimit(10000)


def prepost(graph: GRAPH) -> list[dict[str, list[int]]]:
    """
    Return a list of DFS trees.
    Each tree is a dict mapping each node label to a list of [pre, post] order numbers.
    The graph should be searched in order of the keys in the dictionary.
    """
    visited = set()
    counter = [0]  # Use list to allow modification in nested function
    trees = []

    def dfs(node, tree):
        visited.add(node)
        counter[0] += 1
        pre = counter[0]
        tree[node] = [pre, None]

        # Get neighbors - handle both string and list formats
        neighbors = graph.get(node, [])
        for neighbor in neighbors:
            if neighbor not in visited:
                dfs(neighbor, tree)

        counter[0] += 1
        tree[node][1] = counter[0]

    # Explore roots in insertion order
    for root in graph:
        if root not in visited:
            tree = {}
            dfs(root, tree)
            trees.append(tree)

    return trees


def find_sccs(graph: GRAPH) -> list[set[str]]:
    """
    Return a list of the strongly connected components in the graph.
    The list should be returned in order of sink-to-source
    """
    # Build reverse graph including all nodes
    all_nodes = set(graph.keys())
    for neighbors in graph.values():
        all_nodes.update(neighbors)

    # Create reverse graph maintaining insertion order from original graph
    reverse_graph = {node: [] for node in graph}
    for node in all_nodes:
        if node not in reverse_graph:
            reverse_graph[node] = []
    for node in graph:
        neighbors = graph[node]
        for neighbor in neighbors:
            reverse_graph[neighbor].append(node)

    # First DFS on reverse graph to get post order (iterative)
    visited = set()
    post_order = []

    def dfs_reverse_iterative(start):
        stack = [(start, 0)]
        visited.add(start)
        while stack:
            node, neighbor_idx = stack.pop()
            neighbors = reverse_graph[node]

            # Process remaining neighbors
            found_unvisited = False
            for i in range(neighbor_idx, len(neighbors)):
                neighbor = neighbors[i]
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append((node, i + 1))
                    stack.append((neighbor, 0))
                    found_unvisited = True
                    break

            # If no unvisited neighbors, add to post order
            if not found_unvisited:
                post_order.append(node)

    for node in reverse_graph:
        if node not in visited:
            dfs_reverse_iterative(node)

    # Second DFS on original graph in decreasing post order (iterative)
    visited = set()
    sccs = []

    def dfs_original_iterative(start):
        scc = set()
        stack = [start]
        visited.add(start)
        while stack:
            node = stack.pop()
            scc.add(node)
            neighbors = graph.get(node, [])
            for neighbor in neighbors:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        return scc

    for node in reversed(post_order):
        if node not in visited:
            scc = dfs_original_iterative(node)
            sccs.append(scc)

    return sccs


def classify_edges(graph: GRAPH, trees: list[dict[str, list[int]]]) -> dict[str, set[tuple[str, str]]]:
    """
    Return a dictionary containing sets of each class of edges
    """
    classification = {
        'tree/forward': set(),
        'back': set(),
        'cross': set()
    }

    # Merge all pre/post stamps from the forest
    stamps = {}
    for tree in trees:
        stamps.update(tree)

    # Classify all edges
    for u in graph:
        neighbors = graph[u]
        for v in neighbors:
            u_pre, u_post = stamps[u]
            v_pre, v_post = stamps[v]

            # Check if v is a descendant of u
            if u_pre < v_pre < v_post < u_post:
                classification['tree/forward'].add((u, v))
            # Check if v is an ancestor of u
            elif v_pre < u_pre < u_post < v_post:
                classification['back'].add((u, v))
            # Otherwise it's a cross edge
            else:
                classification['cross'].add((u, v))

    return classification


