# Project Report - Network Analysis SCCs

## Baseline

### Design Experience

I discussed the design with Zach Whitaker. We walked through how depth-first search works when assigning pre- and post-order timestamps. We talked about how to track visited nodes with a set, how to increment a global clock when entering and leaving each node, and how to structure the DFS forest as a list of dictionaries. We also discussed why the order of keys in the Python dictionary matters for the tests, and how neighbor order affects the traversal. Finally, we considered how to reason about the runtime: each node is visited once and each edge is checked once, which leads to linear behavior in the size of the graph.

### Theoretical Analysis - Pre/Post Order Traversal

#### Time 

During DFS, each node is visited exactly once, and every outgoing edge is checked exactly once. That gives a total runtime proportional to the number of vertices plus the number of edges. In Big-O notation, the time complexity is O(|V| + |E|). This bound is tight for both sparse trees (where |E| ≈ |V|) and dense graphs (where |E| ≈ |V|²).

#### Space

The algorithm needs to store a visited set of up to |V| nodes, a dictionary of pre/post timestamps of size |V|, and a recursion stack of depth at most |V|. Apart from the input graph itself, this is linear overhead in the number of vertices. The space complexity is therefore O(|V|).

### Empirical Data


| Density Factor | Size  |    V    |    E    | Time (sec) |
| -------------- | ----- | ------- | ------- | ---------- |
| 0.25           | 10    | 10.0    | 12.8    | 0.0        |
| 0.25           | 50    | 50.0    | 61.6    | 0.0        |
| 0.25           | 100   | 100.0   | 123.5   | 0.0        |
| 0.25           | 500   | 500.0   | 616.1   | 0.0        |
| 0.25           | 1000  | 1000.0  | 1242.3  | 0.001      |
| 0.25           | 2000  | 2000.0  | 2496.5  | 0.001      |
| 0.25           | 4000  | 4000.0  | 4982.6  | 0.003      |
| 0.25           | 8000  | 8000.0  | 9967.0  | 0.007      |
| 0.5            | 10    | 10.0    | 17.7    | 0.0        |
| 0.5            | 50    | 50.0    | 85.2    | 0.0        |
| 0.5            | 100   | 100.0   | 173.1   | 0.0        |
| 0.5            | 500   | 500.0   | 872.2   | 0.002      |
| 0.5            | 1000  | 1000.0  | 1770.4  | 0.001      |
| 0.5            | 2000  | 2000.0  | 3551.4  | 0.002      |
| 0.5            | 4000  | 4000.0  | 7147.2  | 0.005      |
| 0.5            | 8000  | 8000.0  | 14361.9 | 0.009      |
| 1              | 10    | 10.0    | 24.5    | 0.0        |
| 1              | 50    | 50.0    | 134.1   | 0.0        |
| 1              | 100   | 100.0   | 272.5   | 0.0        |
| 1              | 500   | 500.0   | 1429.5  | 0.0        |
| 1              | 1000  | 1000.0  | 2921.5  | 0.001      |
| 1              | 2000  | 2000.0  | 5928.1  | 0.004      |
| 1              | 4000  | 4000.0  | 12010.6 | 0.004      |
| 1              | 8000  | 8000.0  | 24327.1 | 0.008      |
| 2              | 10    | 10.0    | 36.1    | 0.0        |
| 2              | 50    | 50.0    | 239.4   | 0.0        |
| 2              | 100   | 100.0   | 499.2   | 0.0        |
| 2              | 500   | 500.0   | 2710.2  | 0.001      |
| 2              | 1000  | 1000.0  | 5589.5  | 0.001      |
| 2              | 2000  | 2000.0  | 11450.9 | 0.003      |
| 2              | 4000  | 4000.0  | 23462.8 | 0.008      |
| 2              | 8000  | 8000.0  | 47740.4 | 0.021      |
| 3              | 10    | 10.0    | 46.0    | 0.0        |
| 3              | 50    | 50.0    | 356.9   | 0.0        |
| 3              | 100   | 100.0   | 766.3   | 0.0        |
| 3              | 500   | 500.0   | 4321.3  | 0.001      |
| 3              | 1000  | 1000.0  | 8788.2  | 0.001      |
| 3              | 2000  | 2000.0  | 17810.6 | 0.003      |
| 3              | 4000  | 4000.0  | 36212.5 | 0.01       |
| 3              | 8000  | 8000.0  | 73442.4 | 0.029      |


### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: O(|V| + |E|)
- Empirical order of growth (if different from theoretical): 

![Empirical vs Theoretical Plot](/Users/adarench/Downloads/project-scc/empirical_vs_theoretical_baseline.png)

The empirical runtimes scale linearly with |V|+|E|, just as predicted. The fitted coefficient was approximately 3.3 × 10⁻⁷ seconds per node/edge, meaning each graph element incurs ~0.33 microseconds of overhead in Python.  

The data points cluster around the theoretical line, especially for larger graphs where constant factors are less significant. Deviations for smaller graphs can be explained by some measurement noise and Python. Occasional spikes are due to runtime variability such as garbage collection or OS scheduling.

The empirical results confirm that DFS with pre/post order traversal runs in O(|V| + |E|), with only minor noise around the theoretical model.

## Core

### Design Experience

I discussed the SCC design with Zach Whitaker. We focused on **Kosaraju’s algorithm**: (1) build the reverse graph \(G^R\), (2) run DFS on \(G^R\) to obtain nodes in decreasing post time, and (3) run DFS on \(G\) in that order to “peel off” one component per DFS tree. We were careful to preserve the input key order for both root iteration and neighbor traversal so results match the tests. We also confirmed that each SCC is returned as a `set[str]` and that the component list is ordered **sink → source** by using reverse-post order from the first pass.

### Theoretical Analysis - SCC

#### Time 

#### Time 
Kosaraju performs:
1) Reverse-graph construction by scanning every edge once, so O(|V|+|E|).  
2) DFS on O(|V|+|E|)  
3) DFS on reverse-post order O(|V|+|E|)}

Summing linear terms is still linear, so the total time complexity is O(|V| + |E|).


#### Space

We store the original graph input and the reversed graph so O(|V|+|E|). Visited sets, order list, and DFS recursion/stack up to depth O(|V|).
The list of SCC sets whose total size is |V| makes {O(|V|)}

### Empirical Data


| Density Factor | Size  |    V    |    E    | Time (sec) |
| -------------- | ----- | ------- | ------- | ---------- |
| 0.25           | 10    | 10.0    | 12.8    | 0.0        |
| 0.25           | 50    | 50.0    | 61.6    | 0.0        |
| 0.25           | 100   | 100.0   | 123.5   | 0.0        |
| 0.25           | 500   | 500.0   | 616.1   | 0.001      |
| 0.25           | 1000  | 1000.0  | 1242.3  | 0.002      |
| 0.25           | 2000  | 2000.0  | 2496.5  | 0.004      |
| 0.25           | 4000  | 4000.0  | 4982.6  | 0.006      |
| 0.25           | 8000  | 8000.0  | 9967.0  | 0.028      |
| 0.5            | 10    | 10.0    | 17.7    | 0.0        |
| 0.5            | 50    | 50.0    | 85.2    | 0.0        |
| 0.5            | 100   | 100.0   | 173.1   | 0.0        |
| 0.5            | 500   | 500.0   | 872.2   | 0.001      |
| 0.5            | 1000  | 1000.0  | 1770.4  | 0.003      |
| 0.5            | 2000  | 2000.0  | 3551.4  | 0.009      |
| 0.5            | 4000  | 4000.0  | 7147.2  | 0.012      |
| 0.5            | 8000  | 8000.0  | 14361.9 | 0.026      |
| 1              | 10    | 10.0    | 24.5    | 0.0        |
| 1              | 50    | 50.0    | 134.1   | 0.0        |
| 1              | 100   | 100.0   | 272.5   | 0.0        |
| 1              | 500   | 500.0   | 1429.5  | 0.001      |
| 1              | 1000  | 1000.0  | 2921.5  | 0.003      |
| 1              | 2000  | 2000.0  | 5928.1  | 0.005      |
| 1              | 4000  | 4000.0  | 12010.6 | 0.011      |
| 1              | 8000  | 8000.0  | 24327.1 | 0.027      |
| 2              | 10    | 10.0    | 36.1    | 0.0        |
| 2              | 50    | 50.0    | 239.4   | 0.0        |
| 2              | 100   | 100.0   | 499.2   | 0.0        |
| 2              | 500   | 500.0   | 2710.2  | 0.002      |
| 2              | 1000  | 1000.0  | 5589.5  | 0.009      |
| 2              | 2000  | 2000.0  | 11450.9 | 0.007      |
| 2              | 4000  | 4000.0  | 23462.8 | 0.014      |
| 2              | 8000  | 8000.0  | 47740.4 | 0.044      |
| 3              | 10    | 10.0    | 46.0    | 0.0        |
| 3              | 50    | 50.0    | 356.9   | 0.0        |
| 3              | 100   | 100.0   | 766.3   | 0.0        |
| 3              | 500   | 500.0   | 4321.3  | 0.002      |
| 3              | 1000  | 1000.0  | 8788.2  | 0.004      |
| 3              | 2000  | 2000.0  | 17810.6 | 0.01       |
| 3              | 4000  | 4000.0  | 36212.5 | 0.025      |
| 3              | 8000  | 8000.0  | 73442.4 | 0.053      |


### Comparison of Theoretical and Empirical Results

- Theoretical order of growth: O(|V| + |E|)
- Empirical order of growth (if different from theoretical): 

![Empirical vs Theoretical Plot](/Users/adarench/Downloads/project-scc/empirical_vs_theoretical.png)

Using the SCC dataset, the fitted coefficient was approximately 8.09 × 10⁻⁷ seconds per node/edge (about 0.81 per (|V|+|E|) unit). SCC runs are somewhat slower than baseline DFS because Kosaraju performs two DFS passes plus reverse-graph construction, but the growth remains linear in (|V|+|E|).

Observed points cluster around the theoretical line; deviations are larger for very small graphs. Overall, the empirical trend confirms the predicted O(|V|+|E|) complexity for SCC.

## Stretch 1

### Design Experience

For this stretch requirement I again discussed the design with Zach Whitaker. We went over how edge classification depends on the pre/post order timestamps already computed in the baseline phase. We reviewed the definitions:  
- Tree/Forward edges: discovered during DFS when visiting an unvisited child.  
- Back edges: edges pointing from a node to an ancestor in the DFS tree.  
- Cross edges: edges that connect to a node that has already been fully explored (post number assigned).  

We also realized that to implement this, we only need to use the existing timestamps from `prepost`. The hardest part seemed to be correctly comparing pre/post intervals so we walked through that.  If `(u → v)` and `pre[u] < pre[v] < post[v] < post[u]`, then it is a tree/forward edge. If `(u → v)` and `pre[v] < pre[u] < post[u] < post[v]`, then it is a back edge. Otherwise, it is a cross edge.  

### Articulation Points Discussion 

An articulation point (this was cool to learn about) is a node whose removal increases the number of connected components in the graph. In other words, it is a “single point of failure” in the network.

Two real-world examples:

1. Airport Hub  
   - Nodes: airports  
   - Edges: direct flight routes  
   - Articulation point: A major hub like Atlanta (ATL) in the US domestic network. If ATL is removed, large regions of the flight network become disconnected.  
   - Usefulness: Identifying articulation points helps airlines plan redundancy, reroute traffic, and reduce the risk of cascading disruptions.

2. Data Center Switch 
   - Nodes: servers and routers  
   - Edges**: physical or logical connections  
   - Articulation point**: A core switch that connects multiple racks of servers. If this switch fails, the racks are isolated.  
   - Usefulness: Network engineers can design redundant topologies, adding alternative connections to eliminate single points of failure.

These examples show why finding articulation points matters. It reveals vulnerabilities in transportation, communication, and infrastructure networks where being robust and resilient are critical.

## Stretch 2

### Design Experience

I worked with Zach Whitaker to adapt a real-world dataset into our SCC framework. We chose the Slashdot social network dataset from the Stanford SNAP collection. The main design step was converting the raw edge list into the adjacency dictionary format required by our `find_sccs` function. We also discussed scaling: with tens of thousands of nodes and nearly a million edges, efficiency was critical. Since Kosaraju’s algorithm is linear in |V|+|E|, it was well-suited for this dataset. Once the data was loaded, we ran our SCC implementation and summarized the results into key statistics.

### Dataset Description

Dataset: Slashdot Zoo social network (Stanford SNAP).  
Nodes represent individual users.  
Edges are directed “friend” or “foe” links between users.  
After parsing, the dataset contained 82,168 nodes and 948,464 directed edges.  

### Findings Discussion

The SCC analysis revealed 10,559 strongly connected components. The largest SCC was extremely large, with 71,307 nodes, representing the giant core of mutually reachable users. The vast majority of other components were trivial: 10,307 isolated single-node SCCs and a few hundred small groups of size 2–10. Beyond that, only one SCC was larger than 100 nodes (the giant core).  

This distribution shows a highly skewed network structure: most users are either isolated or in tiny reciprocal clusters, but the main body of the network is dominated by a single massive community. The result is consistent with real-world social networks, where a giant strongly connected component usually emerges due to dense interlinking among active users.  

Overall, the SCC algorithm highlighted both the scale of the core user base and the prevalence of isolated or weakly connected nodes, giving insight into the connectivity and robustness of the Slashdot social graph.

