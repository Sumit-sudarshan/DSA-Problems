"""
# [647. Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/)
Medium

Given a string s, return the number of palindromic substrings in it.

A string is a palindrome when it reads the same backward as forward.

A substring is a contiguous sequence of characters within the string.



Example 1:
```
Input: s = "abc"
Output: 3
Explanation: Three palindromic strings: "a", "b", "c".
```
Example 2:
```
Input: s = "aaa"
Output: 6
Explanation: Six palindromic strings: "a", "a", "a", "aa", "aa", "aaa".
```

Constraints:

- 1 <= s.length <= 1000
- s consists of lowercase English letters.

## Approach
Reference: [5.LongestPalindromicSubstring](https://github.com/dipjul/NeetCode-150/blob/7961198c07e09a081fec9fbcc445e315bab042a7/13.%201-D%20Dynamic%20Programming/5.LongestPalindromicSubstring.md)
```
Approach 1:
- expand around every element as a center
- ood length (i,i)
- even length (i,i+1)
- increment for each match

Approach 2:
- Manacher Algorithm
- every element in p[i]
- (p[i]+1)/2
```
## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def countSubStrings(self, s):
        if len(s) < 2:
            return len(s)
        result = 0
        for i in range(0, len(s)):
            // Odd Length
            left, right = i, i
            while left >=0 and right < len(s) and s[left] == s[right]:
                result += 1
                left -=1
                right +=1
            // Even Length
            left = i
            right = i + 1
            while left >=0 and right < len(s) and s[left] == s[right]:
                result += 1
                left -=1
                right +=1
        return result
