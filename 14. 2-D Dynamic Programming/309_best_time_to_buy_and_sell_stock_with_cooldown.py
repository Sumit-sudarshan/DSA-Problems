"""
# [309. Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)
Medium


You are given an array prices where prices[i] is the price of a given stock on the ith day.

Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times) with the following restrictions:

After you sell your stock, you cannot buy stock on the next day (i.e., cooldown one day).
Note: You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).



Example 1:
```
Input: prices = [1,2,3,0,2]
Output: 3
Explanation: transactions = [buy, sell, cooldown, buy, sell]
```
Example 2:
```
Input: prices = [1]
Output: 0
```

Constraints:

- 1 <= prices.length <= 5000
- 0 <= prices[i] <= 1000

## Approach
![image](https://user-images.githubusercontent.com/20329508/167283016-32563379-5dd2-4dd8-8734-2eef1b61807d.png)

```
- From the above options diagram
- we can have two states:
- buying
- selling
- for buying we can either sell or cooldown
- for selling state we must give cooldown before next buying
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:
    def maxProfit(self, prices):
        buy = False
        mp = {}
        return helper(prices, 0, mp, True)

    def helper(self, prices, index, mp, buying):
        if index >= len(prices):
            return 0
        if "("+index+","+buying+" in mp"):
            return mp["("+index+","+buying +"]")
        // in both the cases we have the cooldown
        cooldown = helper(prices, index+1, mp, buying)
        if buying:
            buy = helper(prices, index+1, mp, not buying) - prices[index]
            mp["("+index+"] = "+buying +"", max(cooldown, buy))
        else:
            // we can't buy in next index so we pass the index+2
            sell = helper(prices, index+2, mp, not buying) + prices[index]
            mp["("+index+"] = "+buying +"", max(cooldown, sell))
        return mp["("+index+","+buying +"]")
