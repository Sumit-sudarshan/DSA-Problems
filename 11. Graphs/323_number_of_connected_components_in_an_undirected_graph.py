"""
# [323. Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/)
Medium


Given n nodes labeled from 0 to n - 1 and a list of undirected edges (each edge is a pair of nodes), write a function to find the number of connected components in an undirected graph.

Example 1:
```
Input: n = 5 and edges = [[0, 1], [1, 2], [3, 4]]

0          3
|          |
1 --- 2    4

Output: 2
```
Example 2:
```
Input: n = 5 and edges = [[0, 1], [1, 2], [2, 3], [3, 4]]

0           4
|           |
1 --- 2 --- 3

Output: 1
```
Note: You can assume that no duplicate edges will appear in edges. Since all edges are undirected, [0, 1] is the same as [1, 0] and thus will not appear together in edges.

## Approach
```
1. DFS
- Number of times dfs called is equal to the number of components
2. Union Find
- Take number of nodes as the number of components initially
- if the nodes of an edge are not already connected then decrease the count and union the nodes
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

// 1. DFS
class Solution:
    def countComponents(self, n, edges):
        HashMap<Integer, List<Integer>> graph = new HashMap<Integer, List<Integer>>()
        boolean[] visited = new boolean[n]

        count = 0
        // Step - 1 Build the graph
        for i in range(0, n):
            graph[i] = new ArrayList<Integer>()

        for i in range(0, len(edges)):
            // Make Undirected Graph
            graph[edges[i][0]].add(edges[i][1])
            graph[edges[i][1]].add(edges[i][0])

        // Step -2 run algorithm
        for i in range(0, n):
            if not visited[i]:
                count += 1
                dfs(i, graph, visited)
        return count


    def dfs(self, at, graph, visited):
        visited[at] = True
        for child in graph.get(at:
            if not visited[child]:
                dfs(child, graph, visited)
