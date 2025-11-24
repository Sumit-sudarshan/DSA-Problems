"""
# [919 · Meeting Rooms II]()
Medium

Given an array of meeting time intervals consisting of start and end times [[s1,e1],[s2,e2],...] (si < ei), find the minimum number of conference rooms required.)

> (0,8),(8,10) is not conflict at 8


Example 1
```
Input: intervals = [(0,30),(5,10),(15,20)]
Output: 2
Explanation:
We need two meeting rooms
room1: (0,30)
room2: (5,10),(15,20)
```
Example2
```
Input: intervals = [(2,7)]
Output: 1
Explanation:
Only need one meeting room
```

## Approach
```
Approach 1:
- Create a array of size, largest element - smallest element + 1
- for each interval:
- increment all the index between [start, end)
- keep tracking the max element in that array, that's the answer

Approach 2(Better):
- Sort starting time and ending seperatedly
- Two pointers one from traversing through the start[] and the other through the end[]
- keep track of max count(it would have the answer)
- if pointer pointing at start < pointer pointing at end
- increment the count & move the start pointer forward
- else
- decrement the count & move the end pointer forward
```

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

/**
* Definition of Interval:
* public class Interval:
    *     int start, end
    *     Interval(int start, int end):
        *         this.start = start
        *         this.end = end
        *     }
        * }
        */

        public class Solution:
            /**
            * @param intervals: an array of meeting time intervals
            * @return: the minimum number of conference rooms required
            */
            def minMeetingRooms(self, intervals):
                // Write your code here
                if intervals == None or len(intervals) == 0:
                    return 0
                rooms = 0
                max = intervals[0].end
                min = intervals[0].start

                for i in range(1, len(intervals)):
                    max = max(max, intervals[i].end)
                    min = min(min, intervals[i].start)
                arr = [0] * max-min+1
                for interval in intervals:
                    s = interval.start-min
                    e = interval.end-min
                    for i in range(s, e):
                        arr[i]++
                        rooms = max(rooms, arr[i])
                return rooms
