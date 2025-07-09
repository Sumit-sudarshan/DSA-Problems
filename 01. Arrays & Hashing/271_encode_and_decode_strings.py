"""
# 659 · Encode and Decode Strings

Description
Design an algorithm to encode a list of strings to a string. The encoded string is then sent over the network and is decoded back to the original list of strings.

Please implement encode and decode


Example1
```
Input: ["lint","code","love","you"]
Output: ["lint","code","love","you"]
Explanation:
One possible encode method is: "lint:;code:;love:;you"
```
Example2
```
Input: ["we", "say", ":", "yes"]
Output: ["we", "say", ":", "yes"]
Explanation:
One possible encode method is: "we:;say:;:::;yes"
```
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

public class Solution:
    /*
    * @param strs: a list of strings
    * @return: encodes a list of strings to a single string.
    */
    def encode(self, strs):

        StringBuilder sb = new StringBuilder()
        seperator = '`'
        for str in strs:
            sb.append(len(str))
            sb.append(seperator)
            sb.append(str)
        return sb.toString()

    /*
    * @param str: A string
    * @return: dcodes a single string to a list of strings
    */
    def decode(self, str):

        strs = []
        i = 0
        while i < len(str):
            j = i
            while str[j] != '`':
                j += 1
            len = Integer.parseInt(str.substring(i, j))
            strs.append(str.substring(j+1, j+1+len))
            i = j + 1 + len
        return strs
