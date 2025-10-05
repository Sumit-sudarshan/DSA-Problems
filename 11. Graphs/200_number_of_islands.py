"""
# [200. Number of Islands](https://leetcode.com/problems/number-of-islands/)
Medium


Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.



Example 1:
```
Input: grid = [
["1","1","1","1","0"],
["1","1","0","1","0"],
["1","1","0","0","0"],
["0","0","0","0","0"]
]
Output: 1
```
Example 2:
```
Input: grid = [
["1","1","0","0","0"],
["1","1","0","0","0"],
["0","0","1","0","0"],
["0","0","0","1","1"]
]
Output: 3
```

Constraints:

- m == grid.length
- n == grid[i].length
- 1 <= m, n <= 300
- grid[i][j] is '0' or '1'.

## Approach
```
- DFS
- number of time DFS called is the ans
```

## Soluiton
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def numIslands(self, grid):
        boolean[][] mark = new boolean[len(grid)][grid[0].length]
        res = 0
        for i in range(0, len(grid)):
            for j in range(0, grid[0].length):
                if not mark[i][j] and grid[i][j] == '1':
                    res += 1
                    dfs(grid, i, j, mark)
        return res

    def dfs(self, grid, i, j, mark):
        if i < 0 or i >= len(grid) or j < 0 or j >= grid[0].length or mark[i][j] or grid[i][j] == '0':
            return
        mark[i][j] = True
        dfs(grid, i+1, j, mark)
        dfs(grid, i, j-1, mark)
        dfs(grid, i-1, j, mark)
        dfs(grid, i, j+1, mark)
