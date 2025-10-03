"""
# [130. Surrounded Regions](https://leetcode.com/problems/surrounded-regions/)
Medium


Given an m x n matrix board containing 'X' and 'O', capture all regions that are 4-directionally surrounded by 'X'.

A region is captured by flipping all 'O's into 'X's in that surrounded region.



Example 1:
```
Input: board = [
["X","X","X","X"],
["X","O","O","X"],
["X","X","O","X"],
["X","O","X","X"]]
Output: [
["X","X","X","X"],
["X","X","X","X"],
["X","X","X","X"],
["X","O","X","X"]]
Explanation: Surrounded regions should not be on the border, which means that any 'O' on the border of the board are not flipped to 'X'. Any 'O' that is not on the border and it is not connected to an 'O' on the border will be flipped to 'X'. Two cells are connected if they are adjacent cells connected horizontally or vertically.
```
Example 2:
```
Input: board = [["X"]]
Output: [["X"]]
```

Constraints:

- m == board.length
- n == board[i].length
- 1 <= m, n <= 200
- board[i][j] is 'X' or 'O'.

## Approach
```
- start dfs from all the boundaries
- mark all the cells that can be reach from the dfs as 1
- all those which were not marked 1 and in give board is "0", set them "X"
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def solve(self, board):
        mark = [[0] * board[0 for _ in range(len(board))].length]
        for j in range(0, board[0].length):
            if board[0][j] == 'O':
                dfs(board, 0, j, mark)
        for j in range(0, board[0].length):
            if board[len(board) - 1][j] == 'O':
                dfs(board, len(board) - 1, j, mark)
        for j in range(0, len(board)):
            if board[j][0] == 'O':
                dfs(board, j, 0, mark)
        for j in range(0, len(board)):
            if board[j][board[0].length - 1] == 'O':
                dfs(board, j, board[0].length - 1, mark)
        for i in range(0, len(board)):
            for j in range(0, board[0].length):
                if mark[i][j] == 0 and board[i][j] == 'O':
                    board[i][j] = 'X'

    def dfs(self, grid, i, j, mark):
        if i < 0 or j < 0 or i >= len(grid) or j >= grid[0].length or mark[i][j] == 1 or grid[i][j] == 'X':
            return
        mark[i][j] = 1
        dfs(grid, i, j - 1, mark)
        dfs(grid, i, j + 1, mark)
        dfs(grid, i - 1, j, mark)
        dfs(grid, i + 1, j, mark)
