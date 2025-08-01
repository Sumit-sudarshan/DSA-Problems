"""
# 22. Generate Parentheses
Medium


Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

> Feels like mismatch for the pattern satck

Example 1:
```
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
```
Example 2:
```
Input: n = 1
Output: ["()"]
```

Constraints:

- 1 <= n <= 8

## Approach
```
- Backtracking
- add '(' always and add ')' only if count('(') > count(')')
- add the string into the result when count('(') > count(')') && count('(') == n
- base case: count('(') > n || count(')') > n
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def generateParenthesis(self, n):
        ans = []
        generate(0, n, 0, 0, ans, "")
        return ans

    def generate(self, index, n, lCount, rCount, ans, op):
        if lCount > n or rCount > n:
            return
        if lCount == rCount and lCount == n:
            ans.append(op)
        if lCount > rCount:
            op1 = op + ")"
            generate(index+1, n, lCount, rCount+1, ans, op1)
        op2 = op + "("
        generate(index+1, n, lCount+1, rCount, ans, op2)
