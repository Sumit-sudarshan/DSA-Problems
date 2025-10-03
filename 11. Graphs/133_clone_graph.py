"""
# [133. Clone Graph](https://leetcode.com/problems/clone-graph/)
Medium


Given a reference of a node in a connected undirected graph.

Return a deep copy (clone) of the graph.

Each node in the graph contains a value (`int`) and a list (`List[Node]`) of its neighbors.
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Node:
    public int val
    public List<Node> neighbors
