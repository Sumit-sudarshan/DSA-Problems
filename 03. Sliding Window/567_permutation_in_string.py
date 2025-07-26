"""
# 567. Permutation in String
Medium


Given two strings s1 and s2, return true if s2 contains a permutation of s1, or false otherwise.

In other words, return true if one of s1's permutations is the substring of s2.



Example 1:
```
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```
Example 2:
```
Input: s1 = "ab", s2 = "eidboaoo"
Output: false
```

Constraints:

- 1 <= s1.length, s2.length <= 10<sup>4</sup>
- s1 and s2 consist of lowercase English letters.

## Approach
```
- 2 array of size 26 to keep count of chars present in both the strings[s1 and substring of s2]
- match keeps the number of characters matches in both s1 and substring of s2
- if matches = 26, we have a permutation in that window
- on each window, we check for conditions [ for both the chars(at left and at right) ]:
- increment s2Map[rightCharInd]++ and decrement s2Map[leftCharInd]--
- if the char's count are same increment the matches
- if the char's count differ by 1
- right: s1Map[rightCharInd] + 1 == s2Map[rightCharInd],
- left: s1Map[leftCharInd] - 1 == s2Map[leftCharInd] decrement the matches
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def checkInclusion(self, s1, s2):
        if len(s1) > len(s2):
            return False
        char[] s1Map = new char[26]
        char[] s2Map = new char[26]

        for i in range(0, len(s1)):
            s1Map[s1[i]-'a']++
            s2Map[s2[i]-'a']++

        matches = 0
        for i in range(0, 26):
            if s1Map[i] == s2Map[i]:
                matches += 1
        windowStart = 0
        for windowEnd in range(len(s1), len(s2)):
            if matches == 26:
                rightCharInd = s2[windowEnd]-'a'
            s2Map[rightCharInd]++
            if s1Map[rightCharInd] == s2Map[rightCharInd]:
                matches += 1
            else if(s1Map[rightCharInd] + 1 == s2Map[rightCharInd])
            matches -= 1

            leftCharInd = s2[windowStart]-'a'
            s2Map[leftCharInd]--
            if s1Map[leftCharInd] == s2Map[leftCharInd]:
                matches += 1
            else if(s1Map[leftCharInd] - 1 == s2Map[leftCharInd])
            matches -= 1

            windowStart += 1

        return matches == 26
