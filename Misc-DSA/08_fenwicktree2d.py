"""
# Fenwick Tree
## Introduction

## Approach

## Implementation
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

public class FenwickTree2D:
    int[][] ft

    def FenwickTree2D(self, arr):
        n, m = len(arr), arr[0].length
        ft = new int[n + 1][m + 1]
        build(arr)

    def LSOne(self, n):
        return (n & (-n))
    def build(self, arr):
        for i in range(0, len(arr)):
            for j in range(0, arr[0].length):
                update(i + 1, j + 1, arr[i][j])

    def update(self, row, col, value):
        for i in range(row, len(ft)):
            for j in range(col, ft[0].length):
                ft[i][j] += value

    def querySum(self, row, col):
        sum = 0
        for (i = row; i > 0; i -= LSOne(i)):
            for (j = col; j > 0; j -= LSOne(j)):
                sum += ft[i][j]
        return sum

    def rangeSum(self, x1, y1, x2, y2):
        // Inclusion & Exclusion principle
        return querySum(x2, y2) - querySum(x1 - 1, y2) - querySum(x2, y1 - 1) + querySum(x1 - 1, y1 - 1)
