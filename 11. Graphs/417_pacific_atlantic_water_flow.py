"""
# [417. Pacific Atlantic Water Flow]()
Medium


There is an m x n rectangular island that borders both the Pacific Ocean and Atlantic Ocean. The Pacific Ocean touches the island's left and top edges, and the Atlantic Ocean touches the island's right and bottom edges.

The island is partitioned into a grid of square cells. You are given an m x n integer matrix heights where heights[r][c] represents the height above sea level of the cell at coordinate (r, c).

The island receives a lot of rain, and the rain water can flow to neighboring cells directly north, south, east, and west if the neighboring cell's height is less than or equal to the current cell's height. Water can flow from any cell adjacent to an ocean into the ocean.

Return a 2D list of grid coordinates result where result[i] = [ri, ci] denotes that rain water can flow from cell (ri, ci) to both the Pacific and Atlantic oceans.



Example 1:
```
Input: heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
Output: [[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]
```
Example 2:
```
Input: heights = [[2,1],[1,2]]
Output: [[0,0],[0,1],[1,0],[1,1]]
```

Constraints:

- m == heights.length
- n == heights[r].length
- 1 <= m, n <= 200
- 0 <= heights[r][c] <= 10<sup>5</sup>

## Approach
```
- dfs: start from all the boundary along with respective set for pacific and atlantic
- intersection of both set
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:

    public List<List<Integer>> pacificAtlantic(int[][] heights):
        res = []
        pacific = set()
        atlantic = set()
        rows, cols = len(heights), heights[0].length
        for i in range(0, cols):
            dfs(heights, 0, i, pacific, heights[0][i])
            dfs(heights, rows-1, i, atlantic, heights[rows-1][i])
        for i in range(0, rows):
            dfs(heights, i, 0, pacific, heights[i][0])
            dfs(heights, i, cols-1, atlantic, heights[i][cols-1])
        pacific.retainAll(atlantic)
        for s in pacific:
            String[] arr = s.split(",")
            a = []
            a.append(Integer.parseInt(arr[0]))
            a.append(Integer.parseInt(arr[1]))
            res.append(a)
        return res

    def dfs(self, grid, i, j, visited, prev):
        if i < 0 or j < 0 or i >= len(grid) or j >= grid[0].length or grid[i][j] < prev or i + "," + j in visited:

            visited.append(i + "," + j)
        dfs(grid, i, j - 1, visited, grid[i][j])
        dfs(grid, i, j + 1, visited, grid[i][j])
        dfs(grid, i - 1, j, visited, grid[i][j])
        dfs(grid, i + 1, j, visited, grid[i][j])
