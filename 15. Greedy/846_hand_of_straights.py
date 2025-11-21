"""
# [846. Hand of Straights](https://leetcode.com/problems/hand-of-straights/)
Medium


Alice has some number of cards and she wants to rearrange the cards into groups so that each group is of size groupSize, and consists of groupSize consecutive cards.

Given an integer array hand where hand[i] is the value written on the ith card and an integer groupSize, return true if she can rearrange the cards, or false otherwise.



Example 1:
```
Input: hand = [1,2,3,6,2,3,4,7,8], groupSize = 3
Output: true
Explanation: Alice's hand can be rearranged as [1,2,3],[2,3,4],[6,7,8]
```
Example 2:
```
Input: hand = [1,2,3,4,5], groupSize = 4
Output: false
Explanation: Alice's hand can not be rearranged into groups of 4.
```


Constraints:

- 1 <= hand.length <= 104
- 0 <= hand[i] <= 109
- 1 <= groupSize <= hand.length


> Note: This question is the same as 1296: https://leetcode.com/problems/divide-array-in-sets-of-k-consecutive-numbers/

## Approach
```
// TODO
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def isNStraightHand(self, hand, groupSize):
        if len(hand) % groupSize != 0:
            return False


        mp = {}
        PriorityQueue<Integer> pq = new PriorityQueue<>((a,b)->a-b)

        for i in range(0, len(hand)):
            if not hand[i] in mp:
                pq.append(hand[i])
                mp[hand[i]] = 1
            else:
                mp[hand[i]] = mp[hand[i]+1]

        while not not pq:
            min = pq[-1]
            sz = 0
            while sz < groupSize:
                if not min in mp:
                    return False
                mp[min] = mp[min-1]
                if mp[min] == 0:
                    mp.remove(min)
                    val = pq.popleft()
                    if val != min:
                        return False
                min += 1
                sz += 1

        return True
