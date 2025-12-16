"""

"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class UnionFind:
    int[] root
    int[] rank

    UnionFind(int size):
        root = new int[size]
        rank = new int[size]

        for i in range(0, size):
            root[i] = i
            rank[i] = 0

    def find(self, x):
        if x == root[x]:
            return x
        return root[x] = find(root[x])

    def union(self, x, y):
        rootX = find(x)
        rootY = find(y)

        if rootX != rootY:
            if rank[rootX] > rank[rootY]:
                root[rootY] = rootX
            else if(rank[rootX] < rank[rootY])
            root[rootX] = rootY
            else:
                root[rootY] = rootX
                rank[rootX]++

    def isConnected(self, x, y):
        return find(x) == find(y)
