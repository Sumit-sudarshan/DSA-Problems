"""
# Segment Tree
## Introduction

## Approach

## Implementation
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class SegmentTree: { // the segment tree is stored like a heap array
private int[] st, A
private int n
def left(self, p):
    return p << 1
// same as binary heap operations
def right(self, p):
    return (p << 1) + 1

def build(self, p, L, R):
    if L == R:
        st[p] = L; // store the index
    else { // recursively compute the values
    build(left(p), L, (L + R) / 2)
    build(right(p), (L + R) / 2 + 1, R)
    p1, p2 = st[left(p)], st[right(p)]
    st[p] = (A[p1] <= A[p2]) ? p1 : p2

def rmq(self, p, L, R, i, j):
if i > R or j < L:
    if L >= i and R <= j:

    // compute the min position in the left and right part of the interval
p1 = rmq(left(p), L, (L + R) / 2, i, j)
p2 = rmq(right(p), (L + R) / 2 + 1, R, i, j)

if p1 == -1:
    if p2 == -1:
    return (A[p1] <= A[p2]) ? p1 : p2
// as as in build routine

def update_point(self, p, L, R, idx, new_value):
    // this update code is still preliminary, i == j
    // must be able to update range in the future!
    i, j = idx, idx

    // if the current interval does not intersect
    // the update interval, return this st node value!
    if i > R or j < L:
        return st[p]

    // if the current interval is included in the update range,
    // update that st[node]
    if L == i and R == j:
        A[i] = new_value; // update the underlying array
        return st[p] = L; // this index

    // compute the minimum position in the
    // left and right part of the interval
    int p1, p2
    p1 = update_point(left(p), L, (L + R) / 2, idx, new_value)
    p2 = update_point(right(p), (L + R) / 2 + 1, R, idx, new_value)

    // return the position where the overall minimum is
    return st[p] = (A[p1] <= A[p2]) ? p1 : p2
