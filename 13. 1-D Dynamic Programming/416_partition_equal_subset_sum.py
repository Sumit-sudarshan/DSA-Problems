"""
# [416. Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/)
Medium


Given a non-empty array nums containing only positive integers, find if the array can be partitioned into two subsets such that the sum of elements in both subsets is equal.


Example 1:
```
Input: nums = [1,5,11,5]
Output: true
Explanation: The array can be partitioned as [1, 5, 5] and [11].
```
Example 2:
```
Input: nums = [1,2,3,5]
Output: false
Explanation: The array cannot be partitioned into equal sum subsets.
```

Constraints:

- 1 <= nums.length <= 200
- 1 <= nums[i] <= 100

## Approach
```
- sum of all the elements, if it's odd return false
- otherwise, find whther there is a subset such that it's equal to sum/2
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    Boolean[][] dp
    def canPartition(self, nums):
        sum = 0
        for num in nums:
            sum += num
        if sum%2 != 0:
            return False
        dp = new Boolean[len(nums)][sum/2+1]
        return subsetSum(nums, 0, sum/2)

    // DP
    def subsetSum(self, nums, ind, sum):
        if ind >= len(nums) or sum < 0:
            return False
        if sum == 0:
            return True
        if dp[ind][sum] != None:
            return dp[ind][sum]
        dp[ind][sum]  = subsetSum(nums, ind+1, sum-nums[ind]) or subsetSum(nums, ind+1, sum)
        return dp[ind][sum]

    // Recursion
    def subsetSum2(self, nums, ind, sum):
        if ind >= len(nums):
            return False
        if sum == 0:
            return True
        return subsetSum(nums, ind+1, sum-nums[ind]) or subsetSum(nums, ind+1, sum)
