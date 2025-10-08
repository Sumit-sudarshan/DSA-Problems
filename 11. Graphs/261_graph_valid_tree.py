"""
# [178 · Graph Valid Tree](https://www.lintcode.com/problem/178/)
Medium

Given n nodes labeled from 0 to n - 1 and a list of undirected edges (each edge is a pair of nodes), write a function to check whether these edges make up a valid tree.

You can assume that no duplicate edges will appear in edges. Since all edges are undirected, [0, 1] is the same as [1, 0] and thus will not appear together in edges.


Example 1:
```
Input: n = 5 edges = [[0, 1], [0, 2], [0, 3], [1, 4]]
Output: true.
```
Example 2:
```
Input: n = 5 edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]
Output: false.
```

## Approach
```
- check if number of edges is equal to n-1 or not
- if not equal return false;
- do dfs and put it in a set, size of set should be equal to number of nodes
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

public class Solution:
    /**
    * @param n: An integer
    * @param edges: a list of undirected edges
    * @return: True if it's a valid tree, or False
    */
    def validTree(self, n, edges):
        // write your code here
        if len(edges) != n-1:
            return False
        if n == 0 or n == 1:
            return True
        mark = set()
        graph = {}

        for i in range(0, len(edges)):
            n1 = edges[i][0]
            n2 = edges[i][1]
            List<Integer> arr1 = graph[n1, new ArrayList<>(])
            arr1.append(n2)
            List<Integer> arr2 = graph[n2, new ArrayList<>(])
            arr2.append(n1)
            graph[n1] = arr1
            graph[n2] = arr2
        dfs(graph, 0, mark)
        return len(mark) == n

    def dfs(self, graph, i, mark):
        mark.append(i)
        for node in graph.get(i:
            if not node in mark:
                dfs(graph, node, mark)
