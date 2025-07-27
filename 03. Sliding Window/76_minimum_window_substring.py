"""
# [76. Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
Hard


Given two strings s and t of lengths m and n respectively, return the minimum window substring of s such that every character in t (including duplicates) is included in the window. If there is no such substring, return the empty string "".

The testcases will be generated such that the answer is unique.

A substring is a contiguous sequence of characters within the string.



Example 1:
```
Input: s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
Explanation: The minimum window substring "BANC" includes 'A', 'B', and 'C' from string t.
```
Example 2:
```
Input: s = "a", t = "a"
Output: "a"
Explanation: The entire string s is the minimum window.
```
Example 3:
```
Input: s = "a", t = "aa"
Output: ""
Explanation: Both 'a's from t must be included in the window.
Since the largest window of s only has one 'a', return empty string.
```

Constraints:
- m == s.length
- n == t.length
- 1 <= m, n <= 105
- s and t consist of uppercase and lowercase English letters.

## Approach
```
- Try to increase the window untill we have all the characters of the pattern
- Once we get the pattern, we update the result if length is less than earlier
- Shrink the window while the window have all the required characters & update the result
```

## Solution
### Approach 1
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def minWindow(self, s, t):
        winS, winE = 0, 0
        ans = ""
        tMp = {}
        wMp = {}
        for c in t.toCharArray(:
            tMp[c] = tMp[c, 0+1]
        while winS < len(s) and winE < len(s):
            c = s[winE]
            wMp[c] = wMp[c, 0+1]
            while winS <= winE and satisfy(wMp, tMp):
                if ans == "":
                    ans = s.substring(winS, winE+1)
                ans = (winE-winS+1) < len(ans)?s.substring(winS, winE+1):ans
                wMp[s[winS]] = wMp[s[winS]-1]
                if wMp[s[winS]] == 0:
                    wMp.remove(s[winS])
                winS += 1
            winE += 1
        return ans

    def satisfy(self, wMp, tMp):
        for c in tMp.keySet(:
            if not c in wMp or wMp[c] < tMp[c]:
                return False
        return True
