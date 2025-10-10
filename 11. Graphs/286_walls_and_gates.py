"""
# 663 · Walls and Gates

Medium

Description
You are given a m x n 2D grid initialized with these three possible values.

-1 : A wall or an obstacle.

0 : A gate.

INF - Infinity means an empty room. We use the value 2^31 - 1 = 2147483647 to represent INF as you may assume that the distance to a gate is less than 2147483647.

Fill each empty room with the distance to its nearest gate. If it is impossible to reach a Gate, that room should remain filled with INF


Example 1
```
Input:
[
[2147483647,-1,0,2147483647],
[2147483647,2147483647,2147483647,-1],
[2147483647,-1,2147483647,-1],
[0,-1,2147483647,2147483647]]
Output:
[
[3,-1,0,1],
[2,2,1,-1],
[1,-1,2,-1],
[0,-1,3,4]]

Explanation:
the 2D grid is:
INF  -1  0  INF
INF INF INF  -1
INF  -1 INF  -1
0  -1 INF INF
the answer is:
3  -1   0   1
2   2   1  -1
1  -1   2  -1
0  -1   3   4
```
Example 2
```
Input:
[
[0,-1],
[2147483647,2147483647]]
Output:
[
[0,-1],
[1,2]]
```
Tags
- Breadth First Search/BFS

Company
- Facebook
- Google

## Approach
```
- BFS or Topological Sort
- Start from the grid having 0 (add them to a queue)
- while queue is not empty:
- if neighbour of current position is INF, change it to 1+val coming from the queue and add it to queue
- otherwise take min of neighour's value and 1+val
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

public class Solution:
    /**
    * @param rooms: m x n 2D grid
    * @return: nothing
    */
    def wallsAndGates(self, grid):
        int[][] dirs = {{-1, 0}, {1, 0}, {0, -1}, {0, 1} }
        q = collections.deque()
        n, m = len(grid), grid[0].length
        for i in range(0, n):
            for j in range(0, m):
                if grid[i][j] == 0:
                    q.append(new int[]{i, j})

        while not not q:
            size = len(q)
            for i in range(0, size):
                int[] currPos = q.popleft()
                currI, currJ = currPos[0], currPos[1]
                val = grid[currI][currJ]
                for dir in dirs:
                    if currI + dir[0] < 0 or currJ + dir[1] < 0 or currI + dir[0] >= n or currJ + dir[1] >= m                             or grid[currI + dir[0]][currJ + dir[1]] == -1:
                        continue
                    else if (grid[currI + dir[0]][currJ + dir[1]] == 2147483647):
                        grid[currI + dir[0]][currJ + dir[1]] = 1 + val
                        q.append(new int[] { currI + dir[0], currJ + dir[1] })
                    else:
                        grid[currI + dir[0]][currJ + dir[1]] = min(grid[currI + dir[0]][currJ + dir[1]], 1 + val)

