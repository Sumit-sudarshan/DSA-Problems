"""
# 739. Daily Temperatures
Medium


Given an array of integers temperatures represents the daily temperatures, return an array answer such that answer[i] is the number of days you have to wait after the ith day to get a warmer temperature. If there is no future day for which this is possible, keep answer[i] == 0 instead.



Example 1:
```
Input: temperatures = [73,74,75,71,69,72,76,73]
Output: [1,1,4,2,1,1,0,0]
```
Example 2:
```
Input: temperatures = [30,40,50,60]
Output: [1,1,1,0]
```
Example 3:
```
Input: temperatures = [30,60,90]
Output: [1,1,0]
```

Constraints:

- 1 <= temperatures.length <= 10<sup>5</sup>
- 30 <= temperatures[i] <= 100

## Approach
```
- Use a stack to keep temperatures and indices
- We'll check while peek element is less the current temperature
- We'll pop and res[popped Index] = i-popped Index;
- push each element and index to the stack
```
## TODO: O(1) extra-space
## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def dailyTemperatures(self, temperatures):
        n = len(temperatures)
        Stack<int[]> st = new Stack<>()
        res = [0] * n

        for i in range(0, n):
            while not st.empty() and st[-1][0] < temperatures[i]:
                int[] temp = st.pop()
                res[temp[1]] = i-temp[1]
            st.append(new int[]{temperatures[i], i})

        return res
