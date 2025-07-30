"""
# 155. Min Stack
Easy


Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the MinStack class:

- MinStack() initializes the stack object.
- void push(int val) pushes the element val onto the stack.
- void pop() removes the element on the top of the stack.
- int top() gets the top element of the stack.
- int getMin() retrieves the minimum element in the stack.


Example 1:
```
Input
["MinStack","push","push","push","getMin","pop","top","getMin"]
[[],[-2],[0],[-3],[],[],[],[]]

Output
[null,null,null,null,-3,null,0,-2]

Explanation
MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin(); // return -3
minStack.pop();
minStack.top();    // return 0
minStack.getMin(); // return -2
```

Constraints:

- -231 <= val <= 231 - 1
- Methods pop, top and getMin operations will always be called on non-empty stacks.
- At most 3 * 104 calls will be made to push, pop, top, and getMin.
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Pair:
    int val
    int min

    Pair(int v, int m):
        val = v
        min = m

    def setVal(self, v):
        val = v

    def setMin(self, m):
        min = m
class MinStack:
    Stack<Pair> st
    def MinStack(self):
        st = new Stack<>()

    def push(self, val):
        if st.empty():
            st.append(new Pair(val, val))
        else:
            min = min(st[-1].min, val)
            st.append(new Pair(val,min))

    def pop(self):
        st.pop()

    def top(self):
        return st[-1].val

    def getMin(self):
        return st[-1].min

/**
* Your MinStack object will be instantiated and called as such:
* MinStack obj = new MinStack()
* obj.append(val)
* obj.pop()
* param_3 = obj.top()
* param_4 = obj.getMin()
*/
