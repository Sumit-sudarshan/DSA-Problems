"""
# 3. Longest Substring Without Repeating Characters
Medium


Given a string s, find the length of the longest substring without repeating characters.



Example 1:
```
Input: s = "abcabcbb"
Output: 3
Explanation: The answer is "abc", with the length of 3.
```
Example 2:
```
Input: s = "bbbbb"
Output: 1
Explanation: The answer is "b", with the length of 1.
```
Example 3:
```
Input: s = "pwwkew"
Output: 3
Explanation: The answer is "wke", with the length of 3.
Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.
```

Constraints:

- 0 <= s.length <= 5 * 104
- s consists of English letters, digits, symbols and spaces.
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def lengthOfLongestSubstring(self, s):
        mp = {}
        maxLen, winStart = 0, 0

        for winEnd in range(0, len(s)):
            ch = s[winEnd]
            if ch in mp:
                winStart = max(winStart, mp[ch]+1)
            mp[ch] = winEnd
            maxLen = max(winEnd - winStart + 1, maxLen)
        return maxLen
