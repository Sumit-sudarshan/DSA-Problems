"""
# 15. 3Sum
Medium


Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.



Example 1:
```
Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
```
Example 2:
```
Input: nums = []
Output: []
```
Example 3:
```
Input: nums = [0]
Output: []
```

Constraints:

- 0 <= nums.length <= 3000
- -10<sup>5</sup> <= nums[i] <= 10<sup>5</sup>
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def threeSum(self, nums):
        result = []
        Arrays.sort(nums)
        for i in range(0, len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            search(i, nums, result)
        return result

    def search(self, index, nums, result):
        left, right = index+1, len(nums)-1
        while left < right:
            sum = nums[index] + nums[left] + nums[right]
            if sum == 0:
                result.append(Arrays.asList(nums[index], nums[left], nums[right]))
                left += 1
                right -= 1
                while left < right and nums[left]==nums[left-1]:
                    left += 1
                while left < right and nums[right]==nums[right+1]:
                    right -= 1
            else if(sum < 0):
                left += 1
            else:
                right -= 1
