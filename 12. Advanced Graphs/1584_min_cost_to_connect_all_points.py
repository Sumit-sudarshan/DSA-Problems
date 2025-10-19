"""
# [1584. Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/)
Medium


You are given an array points representing integer coordinates of some points on a 2D-plane, where points[i] = [xi, yi].

The cost of connecting two points [xi, yi] and [xj, yj] is the manhattan distance between them: |xi - xj| + |yi - yj|, where |val| denotes the absolute value of val.

Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.



Example 1:
```
Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
Output: 20
Explanation:

We can connect the points as shown above to get the minimum cost of 20.
Notice that there is a unique path between every pair of points.
```
Example 2:
```
Input: points = [[3,12],[-2,5],[-4,1]]
Output: 18
```

Constraints:

1 <= points.length <= 1000
-106 <= xi, yi <= 106
All pairs (xi, yi) are distinct.

## Approach
```
- MST
- PRIMS Algorithm
```
## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    class Edge:
        int[] x
        int[] y
        int cost
        Edge(int[] x, int[] y):
            this.x = x
            this.y = y
            this.cost = abs(x[0]-y[0])+abs(x[1]-y[1])


    def minCostConnectPoints(self, points):
        // MST
        // prims
        cost = 0
        visited = set(); // to store the visited vertices
        numOfVertices = len(points)
        PriorityQueue<Edge> q = new PriorityQueue<>((a, b)->a.cost-b.cost); // to store the edges based on cost
        visited.append(points[0])
        source = collections.deque(); // sources to determine which node to relax
        source.append(points[0])
        while len(visited) != numOfVertices:
            int[] src = source.popleft()
        putEdges(src, visited, points, q); // put hte edges to the queue
        while not not q:
            Edge edge = q.popleft(); // get the best edge
            if not detectCycle(src, edge.y, visited):
                cost += edge.cost
            visited.append(edge.y)
            source.append(edge.y)
            break; // so that it doesn't look to add the other edges right away
return cost

def putEdges(self, point, set, points, q):
    for pnt in points:
        if pnt != point and not pnt in set:
            q.append(new Edge(point, pnt))

// to detect cycle
def detectCycle(self, a, b, set):
    return a in set and b in set
