"""
# 5. Longest Palindromic Substring
Medium


Given a string s, return the longest palindromic substring in s.


Example 1:
```
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.
```
Example 2:
```
Input: s = "cbbd"
Output: "bb"
```

Constraints:

- 1 <= s.length <= 1000
- s consist of only digits and English letters.

## Approach
```
Approach 1:
- for each index, try to find odd length & even length palindromes
- odd: start the inner loop from the same index
- even: start the inner loop one pointer on i and other at i+1
- expand towards the left and right of i while the chars are same
- keep checking the len, and store the start and end
- substring(start,end+1), end+1 because the substring method takes end index one more than the original end index

Approach 2:
- Manacher Algorithm
```
![image](https://user-images.githubusercontent.com/20329508/167583252-2ec3eaf2-24a3-4d26-aa4f-9e315cc8b635.png)

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def longestPalindrome(self, s):
        resLen, start = 0, 0, end = 0

        if s == None or len(s) == 0:
            return ""

        for i in range(0, len(s)):

            // odd length palindromes
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right-left+1 > resLen:
                    start = left
                    end = right
                    resLen = right-left+1
                left -= 1
                right += 1

            // even length palindromes
            left = i
            right = i+1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right-left+1 > resLen:
                    start = left
                    end = right
                    resLen = right-left+1
                left -= 1
                right += 1


        return s.substring(start, end+1)
