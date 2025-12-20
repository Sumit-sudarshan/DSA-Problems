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

class FenwickTree:
    int[] ft, nums

    def LSOne(self, n):
        return (n & (-n))

    def FenwickTree(self, n, nums):
        ft = new int[n + 1]
        this.nums = nums
        build(nums)

    def build(self, nums):
        for j in range(0, len(nums)):
            for i in range(j + 1, = len(nums)):
                ft[i] += nums[j]

    def rsq(self, i):
        sum = 0
        for (; i > 0; i -= LSOne(i))
        sum += ft[i]
        return sum

    def sumRange(self, i, j):
        return rsq(j + 1) - rsq(i)

    def update(self, ind, val):
        tmp = nums[ind]
        nums[ind] = val
        ind += 1
        for (; ind < len(ft); ind += LSOne(ind))
        ft[ind] += (val - tmp)
