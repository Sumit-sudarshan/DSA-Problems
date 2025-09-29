"""
# [79. Word Search](https://leetcode.com/problems/word-search/)
Medium


Given an m x n grid of characters board and a string word, return true if word exists in the grid.

The word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once.



Example 1:
```
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
Output: true
```
Example 2:
```
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
Output: true
```
Example 3:
```
Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
Output: false
```

Constraints:

- m == board.length
- n = board[i].length
- 1 <= m, n <= 6
- 1 <= word.length <= 15
- board and word consists of only lowercase and uppercase English letters.

### Follow up: Could you use search pruning to make your solution faster with a larger board?

## Approach
```
Backtracking:
- 4 choices top, down, left & right moves
- mark the element we are accessing
- if we match the word, we get the ans
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def exist(self, board, word):
        boolean[] res = new boolean[1]
        boolean[][] mark = new boolean[len(board)][board[0].length]
        for i in range(0, len(board)):
            for j in range(0, board[0].length):
                if board[i][j] == word[0]:
                    backtrack(board, word, mark, i, j, res)
                    if res[0] == True:
                        return True
        return False

    def backtrack(self, board, word, mark, i, j, res):
        if len(word) == 0:
            res[0] = True
            return
        if i >= len(board) or j >= board[0].length or i < 0 or j < 0 or mark[i][j]:
            return

        if word[0] == board[i][j]:
            mark[i][j] = True
            if i >= 0:
                backtrack(board, word.substring(1), mark, i - 1, j, res)
            if j >= 0:
                backtrack(board, word.substring(1), mark, i, j - 1, res)
            if i < len(board):
                backtrack(board, word.substring(1), mark, i + 1, j, res)
            if j < board[0].length:
                backtrack(board, word.substring(1), mark, i, j + 1, res)
            mark[i][j] = False
