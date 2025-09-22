"""
# [131. Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/)
Medium


Given a string s, partition s such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of s.

A palindrome string is a string that reads the same backward as forward.



Example 1:
```
Input: s = "aab"
Output: [["a","a","b"],["aa","b"]]
```
Example 2:
```
Input: s = "a"
Output: [["a"]]
```

Constraints:

- 1 <= s.length <= 16
- s contains only lowercase English letters.

## Approach
```
- backtracking
- go through all possible combination of substring
- if the substring is palindrome add it to the tmp result and backtrack
- if substring becomes empty then add tmp result to the result

```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def partition(self, s):
        List<List<String>> result = new ArrayList()
        helper(s, new ArrayList<String>(), result)
        return result

    def helper(self, s, step, result):
        if s == None or len(s) == 0:
            result.append(new ArrayList<>(step))
            return

        for i in range(1, = len(s)):
            temp = s.substring(0, i)
            if isPalindrome(temp):
                step.append(temp)
                helper(s.substring(i, len(s)), step, result)
                step.remove(len(step)-1)
        return

    def isPalindrome(self, s):
        start, end = 0, len(s)-1
        while start <= end:
            if s[start += 1] != s[end -= 1]:
                return False
        return True
