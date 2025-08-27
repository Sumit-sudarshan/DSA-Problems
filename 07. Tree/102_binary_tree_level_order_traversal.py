"""
# 102. Binary Tree Level Order Traversal
Medium


Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from left to right, level by level).



Example 1:

```
Input: root = [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```
Example 2:
```
Input: root = [1]
Output: [[1]]
```
Example 3:
```
Input: root = []
Output: []
```

Constraints:

- The number of nodes in the tree is in the range [0, 2000].
- -1000 <= Node.val <= 1000

## Approach
```
- Use Queue to insert the nodes
- for each level we'll poll node and check if left or right of it is not null then add left or right of it to the queue
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

/**
* Definition for a binary tree node.
* public class TreeNode:
    *     int val
    *     TreeNode left
    *     TreeNode right
    *     TreeNode() {}
    *     TreeNode(int val) { this.val = val; }
    *     TreeNode(int val, TreeNode left, TreeNode right):
        *         this.val = val
        *         this.left = left
        *         this.right = right
        *     }
        * }
        */
        class Solution:
            def levelOrder(self, root):
                result = []
                if root == None:
                    return result
                queue = collections.deque()
                queue.append(root)

                while not not queue:
                    levelSize = len(queue)
                    List<Integer> currLevel = new ArrayList<>(levelSize)

                    for i in range(0, levelSize):
                        TreeNode currNode = queue.popleft()
                        currLevel.append(currNode.val)
                        if currNode.left != None:
                            queue.append(currNode.left)
                        if currNode.right != None:
                            queue.append(currNode.right)

                    result.append(currLevel)
                return result
