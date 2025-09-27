"""
# [51. N-Queens](https://leetcode.com/problems/n-queens/)
Hard

The n-queens puzzle is the problem of placing n queens on an n x n chessboard such that no two queens attack each other.

Given an integer n, return all distinct solutions to the n-queens puzzle. You may return the answer in any order.

Each solution contains a distinct board configuration of the n-queens' placement, where 'Q' and '.' both indicate a queen and an empty space, respectively.



Example 1:
```
Input: n = 4
Output: [[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
Explanation: There exist two distinct solutions to the 4-queens puzzle as shown above
```
Example 2:
```
Input: n = 1
Output: [["Q"]]
```

Constraints:
- 1 <= n <= 9

## Approach
```
- Backtracking
- Used 3 boolean arrays to mark row, left diagonal and rightdiagonal
- r-c could be -ve so we add the n-1 to it
- for each column,
-  we go through  each row and check whether we can place the queen or not
- if possible then we place the column index at the row[]
- recursive call to next column
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

// Do not try this at home
class Solution:
    int[] row
    boolean[] rw, ld, rd
    def solveNQueens(self, n):
        row = new int[n]
        rw = new boolean[n]
        ld = new boolean[2*n-1]
        rd = new boolean[2*n-1]
        ans = []
        backtrack(0, n, ans)
        return ans

    def backtrack(self, c, n, ans):
        if c == n:
            ans.append(printer(row, n))
        for r in range(0, n):
            if not rw[r] and not ld[r - c + n - 1] and not rd[r + c]:
                rw[r] = ld[r - c + n - 1] = rd[r + c] = True
                row[c] = r
                backtrack(c+1,n,ans)
                rw[r] = ld[r - c + n - 1] = rd[r + c] = False

    def printer(self, row, n):
        res = []
        for i in range(0, n):
            StringBuilder sb = new StringBuilder(n)
            for j in range(0, n):
                if j == row[i]:
                    sb.append('Q')
                else:
                    sb.append('.')
            res.append(sb.toString())
        return res
