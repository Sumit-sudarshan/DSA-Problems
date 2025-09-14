"""
# [208. Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/)
Medium


A trie (pronounced as "try") or prefix tree is a tree data structure used to efficiently store and retrieve keys in a dataset of strings. There are various applications of this data structure, such as autocomplete and spellchecker.

Implement the Trie class:

- `Trie()` Initializes the trie object.
- `void insert(String word)` Inserts the string word into the trie.
- `boolean search(String word)` Returns true if the string word is in the trie (i.e., was inserted before), and false otherwise.
- `boolean startsWith(String prefix)` Returns true if there is a previously inserted string word that has the prefix prefix, and false otherwise.


Example 1:
```
Input
["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
[[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Output
[null, null, true, false, true, null, true]

Explanation
Trie trie = new Trie();
trie.insert("apple");
trie.search("apple");   // return True
trie.search("app");     // return False
trie.startsWith("app"); // return True
trie.insert("app");
trie.search("app");     // return True
```

Constraints:

- 1 <= word.length, prefix.length <= 2000
- word and prefix consist only of lowercase English letters.
- At most 3 * 10<sup>4</sup> calls in total will be made to insert, search, and startsWith.

## Approach
```
26 links, end marker
[          ,          , ...26]
/ . . . 26 \ /..26..\

```
## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Trie:
    TrieNode root
    def Trie(self):
        root = new TrieNode()

    def insert(self, word):
        TrieNode curr  = root
        for i in range(0, len(word)):
            ind = word[i]-'a'

            if curr.node[ind] != None:
                curr = curr.node[ind]
            else:
                curr.node[ind] = new TrieNode()
                curr = curr.node[ind]
        curr.end = True

    def search(self, word):
        TrieNode curr = root
        for i in range(0, len(word)):
            ind = word[i]-'a'
            if curr.node[ind] != None:
                curr = curr.node[ind]
            else:
                return False
        return curr.end == True

    def startsWith(self, prefix):
        TrieNode curr = root
        for i in range(0, len(prefix)):
            ind = prefix[i]-'a'
            if curr.node[ind] != None:
                curr = curr.node[ind]
            else:
                return False
        return True

class TrieNode:
    TrieNode[] node = new TrieNode[26]
    boolean end

/**
* Your Trie object will be instantiated and called as such:
* Trie obj = new Trie()
* obj.insert(word)
* param_2 = obj.search(word)
* param_3 = obj.startsWith(prefix)
*/
