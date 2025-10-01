"""
# [90. Subsets II](https://leetcode.com/problems/subsets-ii/)
Medium


Given an integer array nums that may contain duplicates, return all possible subsets (the power set).

The solution set must not contain duplicate subsets. Return the solution in any order.



Example 1:
```
Input: nums = [1,2,2]
Output: [[],[1],[1,2],[1,2,2],[2],[2,2]]
```
Example 2:
```
Input: nums = [0]
Output: [[],[0]]
```

Constraints:

- 1 <= nums.length <= 10
- -10 <= nums[i] <= 10

## Approach
Ref: [1.Subsets](https://github.com/dipjul/NeetCode-150/blob/13aea2145a56c73ef5e1b8ea0b5cbe94745415e9/10.%20Backtracking/1.Subsets.md)
```
Same as Subsets
- to skip duplicates, before making the 2nd backtracking call we check the current and next element
- while those are equal we keep skipping to the next index
```
## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def subsetsWithDup(self, nums):
        ans = []
        Arrays.sort(nums)
        backtrack(nums, 0, new ArrayList<>(), ans)
        return ans

    def backtrack(self, nums, index, tmp, ans):
        if index > len(nums):
            return
        if index == len(nums):
            ans.append(new ArrayList<>(tmp))
            return
        tmp.append(nums[index])
        backtrack(nums, index+1, tmp, ans)
        tmp.remove(len(tmp)-1)
        while index+1 < len(nums) and nums[index] == nums[index+1]:
            index += 1
        backtrack(nums, index+1, tmp, ans)
