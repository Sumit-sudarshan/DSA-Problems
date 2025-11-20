"""
# [678. Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/)
Medium


Given a string s containing only three types of characters: '(', ')' and '*', return true if s is valid.

The following rules define a valid string:

Any left parenthesis '(' must have a corresponding right parenthesis ')'.
Any right parenthesis ')' must have a corresponding left parenthesis '('.
Left parenthesis '(' must go before the corresponding right parenthesis ')'.
'*' could be treated as a single right parenthesis ')' or a single left parenthesis '(' or an empty string "".


Example 1:
```
Input: s = "()"
Output: true
```
Example 2:
```
Input: s = "(*)"
Output: true
```
Example 3:
```
Input: s = "(*))"
Output: true
```

Constraints:

1 <= s.length <= 100
s[i] is '(', ')' or '*'.

## Approach
```
Approach 1:
- backtrack
- count+1 if '('
- count-1 if ')'
- For '*':
- 3 calls: count+1, count-1, count+0
- dp (index, count) = true/false

Approach 2: greedy
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    Boolean[][] dp

    def checkValidString(self, s):
        dp = new Boolean[len(s)][len(s)]
        return backtrack(s, 0, 0)

    def backtrack(self, s, index, count):
        if count < 0 or (index >= len(s) and count > 0):
            return False
        if index >= len(s) and count == 0:
            return True
        if dp[index][count] != None:
            return dp[index][count]
        if s[index] == '*':
            dp[index][count] = (backtrack(s, index + 1, count + 1) ||
            backtrack(s, index + 1, count - 1) ||
            backtrack(s, index + 1, count))
        else if (s[index] == '('):
            dp[index][count] = backtrack(s, index + 1, count + 1)
        else:
            dp[index][count] = backtrack(s, index + 1, count - 1)
        return dp[index][count]
