"""
# 20. Valid Parentheses
Easy


Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

- Open brackets must be closed by the same type of brackets.
- Open brackets must be closed in the correct order.


Example 1:
```
Input: s = "()"
Output: true
```
Example 2:
```
Input: s = "()[]{}"
Output: true
```
Example 3:
```
Input: s = "(]"
Output: false
```

Constraints:

- 1 <= s.length <= 104
- s consists of parentheses only '()[]{}'.
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def isValid(self, s):
        Stack<Character> st = new Stack<>()

        for i in range(0, len(s)):
            c = s[i]
            if c == '(' or c == '{' or c == '[':
                st.append(c)
            else if(c == ')' and not st.empty()):
                ch = st.pop()
                if ch != '(':
                    return False
            else if(c == '}' and not st.empty()):
                ch = st.pop()
                if ch != '{':
                    return False
            else if(c == ']' and not st.empty()):
                ch = st.pop()
                if ch != '[':
                    return False
            else:
                return False

        return st.empty()
