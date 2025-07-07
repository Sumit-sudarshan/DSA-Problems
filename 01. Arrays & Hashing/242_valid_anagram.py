"""
# 242. Valid Anagram
Easy

Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.



Example 1:
```
Input: s = "anagram", t = "nagaram"
Output: true
```
Example 2:
```
Input: s = "rat", t = "car"
Output: false
```

Constraints:

- 1 <= s.length, t.length <= 5 * 104
- s and t consist of lowercase English letters.
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False

        chars = [0] * 26

        for i in range(0, len(s)):
            chars[s[i]-'a']++
            chars[t[i]-'a']--


        for n in chars:
            if n != 0:
                return False

        return True
