"""
# BFS on Graph
• Undiscovered – the vertex is in its initial, virgin state.

• Discovered – the vertex has been found, but we have not yet checked out
all its incident edges.

• Processed – the vertex after we have visited all of its incident edges
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

public class Graph:
    public Map<Integer, List<int[]>> adjList

    public int nvertices

    public int nedges

    public int[] degree

    public boolean directed



    def Graph(self, v):
        degree = new int[v]
        nvertices = v
        nedges = 0
        adjList = new HashMap<>()
        for i in range(0, v):
            adjList[i] = new ArrayList<>()

    def Graph(self, v, directed):
        this(v)
        if directed:
            this.directed = True

    def insertEdge(self, x, y, weight, directed):
        List<int[]> list = adjList[x]
        tmp = [0] * 2
        tmp[0] = y
        tmp[1] = weight
        list.append(tmp)
        adjList[x] = list
        if not directed:
            List<int[]> list2 = adjList[y]
            tmp2 = [0] * 2
            tmp2[0] = x
            tmp2[1] = weight
            list2.append(tmp2)
            adjList[y] = list2


    def insertEdge(self, x, y, directed):
        insertEdge(x, y, 0, directed)
