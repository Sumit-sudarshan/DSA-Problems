"""
# [17. Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/)
Medium


Given a string containing digits from 2-9 inclusive, return all possible letter combinations that the number could represent. Return the answer in any order.

A mapping of digit to letters (just like on the telephone buttons) is given below. Note that 1 does not map to any letters.





Example 1:
```
Input: digits = "23"
Output: ["ad","ae","af","bd","be","bf","cd","ce","cf"]
```
Example 2:
```
Input: digits = ""
Output: []
```
Example 3:
```
Input: digits = "2"
Output: ["a","b","c"]
```

Constraints:

- 0 <= digits.length <= 4
- digits[i] is a digit in the range ['2', '9'].

## Approach
```
Backtrack:
char chs[] = mp.get(str.charAt(i));
for(int j = 0; j < chs.length; j++) {
recursive(str, i+1, s+chs[j], res); - stmt
}
stmt is equivalent to:
String s = s+chs[j];
recursive(str, i+1, s, res);
s = s.substring(0,s.length()-1);
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    Map<Character, char[]> mp
    def letterCombinations(self, digits):
        if digits.equals(""):
            return new ArrayList<>()
        mp = new HashMap<>()
        mp['2'] = new char[]{'a', 'b', 'c'}
        mp['3'] = new char[]{'d', 'e', 'f'}
        mp['4'] = new char[]{'g', 'h', 'i'}
        mp['5'] = new char[]{'j', 'k', 'l'}
        mp['6'] = new char[]{'m', 'n', 'o'}
        mp['7'] = new char[]{'p', 'q', 'r', 's'}
        mp['8'] = new char[]{'t', 'u', 'v'}
        mp['9'] = new char[]{'w', 'x', 'y', 'z'}
        res = []
        recursive(digits, 0, "", res)
        return res

    def recursive(self, str, i, s, res):
        if i > len(str):
            return
        if i == len(str):
            res.append(s)
            return
        char chs[] = mp[str[i]]
        for j in range(0, len(chs)):
            recursive(str, i+1, s+chs[j], res)

