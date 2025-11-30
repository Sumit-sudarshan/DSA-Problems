"""
# [43. Multiply Strings](https://leetcode.com/problems/multiply-strings/)
Medium


Given two non-negative integers num1 and num2 represented as strings, return the product of num1 and num2, also represented as a string.

Note: You must not use any built-in BigInteger library or convert the inputs to integer directly.



Example 1:
```
Input: num1 = "2", num2 = "3"
Output: "6"
```
Example 2:
```
Input: num1 = "123", num2 = "456"
Output: "56088"
```

Constraints:

- 1 <= num1.length, num2.length <= 200
- num1 and num2 consist of digits only.
- Both num1 and num2 do not contain any leading zero, except the number 0 itself.

## Approach
```
- Reverse the number strings
- StringBuilder(mutable string) of 400 size, as num1 & num2 of 200 length at max
- calculate the multiplication and store overwrite it at the i+j position
- after each inner loop, we insert the carry at i+j position, j would be 1 position more the the original length of the second number
- reverse the string
- remove all the leading 0s
- return 0 if result string size is zero or else return thr result string
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def multiply(self, num1, num2):
        StringBuilder sb = new StringBuilder()
        for i in range(0, 400):
        sb.append(0)
        num1 = reverse(num1)
        num2 = reverse(num2)
        if len(num1) > len(num2):
            tmp = num1
            num1  = num2
            num2 = tmp
        carry = 0
        i, j = 0, 0
        for i in range(0, len(num2)):
            carry = 0
            for j in range(0, len(num1)):
                a = num2[i]-'0'
                b = num1[j]-'0'
                n = a * b + carry
                prev = sb[i+j]-'0'
                sum = (prev + n) % 10
                carry = (n+prev) / 10
                sum +='0'
                sb.setCharAt(i + j, (char) sum)
            sb.setCharAt(i+j, (char) (carry+'0'))

        sb.setCharAt(i+j-1, (char) (carry+'0'))
        sb.reverse()
        ind = 0
        while len(sb) > 0 and sb[ind] == '0':
            sb.deleteCharAt(ind)
        return len(sb) == 0?"0":sb.toString()

    def reverse(self, s):
        StringBuilder sb = new StringBuilder(s)
        sb.reverse()
        return sb.toString()
