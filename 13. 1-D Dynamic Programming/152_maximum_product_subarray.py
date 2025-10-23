"""
# [152. Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/)
Medium


Given an integer array nums, find a contiguous non-empty subarray within the array that has the largest product, and return the product.

The test cases are generated so that the answer will fit in a 32-bit integer.

A subarray is a contiguous subsequence of the array.



Example 1:
```
Input: nums = [2,3,-2,4]
Output: 6
Explanation: [2,3] has the largest product 6.
```
Example 2:
```
Input: nums = [-2,0,-1]
Output: 0
Explanation: The result cannot be 2, because [-2,-1] is not a subarray.
```

Constraints:

- 1 <= nums.length <= 2 * 10<sup>4</sup>
- -10 <= nums[i] <= 10
- The product of any prefix or suffix of nums is guaranteed to fit in a 32-bit integer.

## Approach
```
- two variable to keep max & min at that index
- result, initially stores the max element present in the array
- if we encounter 0, min and max set to 1
- else
- min = min(min*arr[i],max*arr[i],arr[i])
- max = max(prevMin*arr[i], max*arr[i], arr[i])
- result = max(max, result)
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def maxProduct(self, nums):
        n = len(nums)
        min, max = nums[0], nums[0]
        result = nums[0]

        for i in range(1, n):
        result = max(result, nums[i])

        for i in range(1, n):
            if nums[i] == 0:
                min = 1
                max = 1
            else:
                tmp1 = min
                min = min(min*nums[i], Math.min(max*nums[i], nums[i]))
                max = max(tmp1*nums[i], Math.max(max*nums[i], nums[i]))
                result = max(result, max)

        return result
