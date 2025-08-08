"""
# [4. Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)
Hard


Given two sorted arrays nums1 and nums2 of size m and n respectively, return the median of the two sorted arrays.

The overall run time complexity should be O(log (m+n)).



Example 1:
```
Input: nums1 = [1,3], nums2 = [2]
Output: 2.00000
Explanation: merged array = [1,2,3] and median is 2.
```
Example 2:
```
Input: nums1 = [1,2], nums2 = [3,4]
Output: 2.50000
Explanation: merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5.
```

Constraints:
- nums1.length == m
- nums2.length == n
- 0 <= m <= 1000
- 0 <= n <= 1000
- 1 <= m + n <= 2000
- -10<sup>6</sup> <= nums1[i], nums2[i] <= 10<sup>6</sup>

## Approach

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        if len(nums1) > len(nums2):
            return findMedianSortedArrays(nums2, nums1)
        total = len(nums1) + len(nums2)
        half = (total + 1) / 2
        l, r = 0, len(nums1)
        result = 0d
        while l <= r:
            i = l + (r - l) / 2
            j = half - i
            nums1L = i > 0 ? nums1[i-1]:float('-inf')
            nums1R = i < len(nums1) ? nums1[i]:float('inf')
            nums2L = j > 0 ? nums2[j-1]:float('-inf')
            nums2R = j < len(nums2) ? nums2[j]:float('inf')

            if nums1L <= nums2R and nums2L <= nums1R:
                if total % 2 == 0:
                    return (max(nums1L, nums2L) + min(nums1R, nums2R)) / 2.0
                else:
                    return max(nums1L, nums2L)
            else if(nums1L > nums2R):
                r = i - 1
            else:
                l = i + 1
        return result
