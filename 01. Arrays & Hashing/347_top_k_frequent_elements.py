"""
# 347. Top K Frequent Elements
Medium

Given an integer array nums and an integer k, return the k most frequent elements. You may return the answer in any order.



Example 1:
```
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
```
Example 2:
```
Input: nums = [1], k = 1
Output: [1]
```

Constraints:

- 1 <= nums.length <= 105
- k is in the range [1, the number of unique elements in the array].
- It is guaranteed that the answer is unique.


### Follow up: Your algorithm's time complexity must be better than O(n log n), where n is the array's size.
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def topKFrequent(self, nums, k):
        mp = {}
        res = [0] * k
        for num in nums:
            mp[num] = mp[num, 0+1]
        PriorityQueue<Pair> pq = new PriorityQueue<>((a,b)->b.val-a.val)
        for key in mp.keySet(:
        pq.append(new Pair(key, mp[key]))
        for i in range(0, k):
        res[i] = pq.popleft().key

        return res

class Pair:
    int key
    int val

    Pair(int k, int v):
        key = k
        val = v
