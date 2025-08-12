"""
# 981. Time Based Key-Value Store
Medium


Design a time-based key-value data structure that can store multiple values for the same key at different time stamps and retrieve the key's value at a certain timestamp.

Implement the TimeMap class:
- `TimeMap()` Initializes the object of the data structure.
- `void set(String key, String value, int timestamp)` Stores the key key with the value value at the given time timestamp.
- `String get(String key, int timestamp)` Returns a value such that set was called previously, with timestamp_prev <= timestamp. If there are multiple such values, it returns the value associated with the largest timestamp_prev. If there are no values, it returns "".


Example 1:
```
Input
["TimeMap", "set", "get", "get", "set", "get", "get"]
[[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]]
Output
[null, null, "bar", "bar", null, "bar2", "bar2"]

Explanation
TimeMap timeMap = new TimeMap();
timeMap.set("foo", "bar", 1);  // store the key "foo" and value "bar" along with timestamp = 1.
timeMap.get("foo", 1);         // return "bar"
timeMap.get("foo", 3);         // return "bar", since there is no value corresponding to foo at timestamp 3 and timestamp 2, then the only value is at timestamp 1 is "bar".
timeMap.set("foo", "bar2", 4); // store the key "foo" and value "bar2" along with timestamp = 4.
timeMap.get("foo", 4);         // return "bar2"
timeMap.get("foo", 5);         // return "bar2"
```

Constraints:

- 1 <= key.length, value.length <= 100
- key and value consist of lowercase English letters and digits.
- 1 <= timestamp <= 107
- All the timestamps timestamp of set are strictly increasing.
- At most 2 * 105 calls will be made to set and get.

## Approach

## Solution
"""

import collections
import heapq
import math
from typing import List, Dict, Set, Optional, Tuple

class TimeMap:
    class Pair:
        int timestamp
        String value

        Pair(String value, int timestamp):
            this.value = value
            this.timestamp = timestamp

    Map<String, List<Pair>> mp

    def TimeMap(self):
        mp = new HashMap<>()

    def set(self, key, value, timestamp):
        if not key in mp:
            mp[key] = new ArrayList<>()
        mp[key].add(new Pair(value, timestamp))

    def get(self, key, timestamp):
        ans = ""
        if not key in mp:
            return ans
        List<Pair> list = mp[key]

        index = binarSearch(list, timestamp)
        if index == -1:
            return ans

        ans = list[index].value
        return ans

    def binarSearch(self, list, timestamp):
        l = 0
        r = len(list) - 1
        while l <= r:
            mid = l + (r - l) / 2
            if list[mid].timestamp == timestamp:
                return mid
            else if (list[mid].timestamp < timestamp):
                l = mid + 1
            else:
                r = mid - 1
        return r



/**
* Your TimeMap object will be instantiated and called as such:
* TimeMap obj = new TimeMap()
* obj.set(key,value,timestamp)
* param_2 = obj[key,timestamp]
*/
