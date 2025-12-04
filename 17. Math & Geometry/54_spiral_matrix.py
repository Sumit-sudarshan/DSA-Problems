"""
# 54. Spiral Matrix
Medium


Given an m x n matrix, return all elements of the matrix in spiral order.



Example 1:
```
Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
```
Example 2:
```
Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
```

Constraints:

- m == matrix.length
- n == matrix[i].length
- 1 <= m, n <= 10
- -100 <= matrix[i][j] <= 100

## Approach
```

```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def spiralOrder(self, matrix):
        res = []
        m = len(matrix) - 1
        n = matrix[0].length - 1
        sr, sc = 0, 0
        i, j = sr, sc
        while sc <= n or sr <= m:

            // 1st row
            while j <= n:
                res.append(matrix[i][j])
                j += 1
            sr += 1
            j = n
            i = sr

            // condition
            if i > m or j > n:
                break
            // last colunm
            while i <= m:
                res.append(matrix[i][j])
                i += 1
            n -= 1
            i = m
            j = n

            if i > m or j > n:
                break

            // last row
            while j >= sc:
                res.append(matrix[i][j])
                j -= 1
            m -= 1
            j = sc
            i = m

            if i > m or j > n:
                break
            // 1st column
            while i >= sr:
                res.append(matrix[i][j])
                i -= 1
            sc += 1
            i = sr
            j = sc

            if i > m or j > n:
                break
        return res
