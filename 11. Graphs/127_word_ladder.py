"""
# [127. Word Ladder](https://leetcode.com/problems/word-ladder/)
Hard


A transformation sequence from word beginWord to word endWord using a dictionary wordList is a sequence of words `beginWord -> s1 -> s2 -> ... -> sk` such that:

- Every adjacent pair of words differs by a single letter.
- Every si for 1 <= i <= k is in wordList. Note that beginWord does not need to be in wordList.
- sk == endWord

Given two words, beginWord and endWord, and a dictionary wordList, return the number of words in the shortest transformation sequence from beginWord to endWord, or 0 if no such sequence exists.



Example 1:
```
Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log","cog"]
Output: 5
Explanation: One shortest transformation sequence is "hit" -> "hot" -> "dot" -> "dog" -> cog", which is 5 words long.
```
Example 2:
```
Input: beginWord = "hit", endWord = "cog", wordList = ["hot","dot","dog","lot","log"]
Output: 0
Explanation: The endWord "cog" is not in wordList, therefore there is no valid transformation sequence.
```

Constraints:

- 1 <= beginWord.length <= 10
- endWord.length == beginWord.length
- 1 <= wordList.length <= 5000
- wordList[i].length == beginWord.length
- beginWord, endWord, and wordList[i] consist of lowercase English letters.
- beginWord != endWord
- All the words in wordList are unique.

## Approach
```
- Add the begin word to the wordList
- Create a graph such that neighbours of each node is differ by one character
- eg. fog would be neighbour of cog
- if endWord not present in the graph return 0
- How to find if two words are neighbour?
- Loop through the two words, whenever it differs increment the count
- if count == 1 return true else false
- Start bfs search from the beginWord untill we reach the endWord
- Keep count of distance from beginWord, return distance
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class Solution:

    def ladderLength(self, beginWord, endWord, wordList):
        graph = {}
        wordList.append(0, beginWord)
        for i in range(0, len(wordList)):
            for j in range(i + 1, len(wordList)):
                s1 = wordList[i]
                s2 = wordList[j]
                if differByOne(s1, s2):
                    List<String> arr1 = graph[s1, new ArrayList<>(])
                    arr1.append(s2)
                    List<String> arr2 = graph[s2, new ArrayList<>(])
                    arr2.append(s1)
                    graph[s1] = arr1
                    graph[s2] = arr2

        if not endWord in graph:

            q = collections.deque()

        q.append(beginWord)

        if len(q) == 0:
            visited = set()
        pathSize = 0
        while not not q:
            size = len(q)
            pathSize += 1
            for i in range(0, size):
                s1 = q.popleft()
                visited.append(s1)
                if s1.equals(endWord):
                    for s in graph.get(s1:
                    if not s in visited) q.offer(s:

            return 0

    private boolean differByOne(String word1, String word2):
        if len(word1) != len(word2):
            n = len(word1)
        count = 0
        for i in range(0, n):
            if word1[i] != word2[i]:
                count += 1
                if count > 1:
            return count == 1
