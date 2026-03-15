# @before-stub-for-debug-begin
from python3problem354 import *
from typing import *
import bisect
# @before-stub-for-debug-end

#
# @lc app=leetcode id=354 lang=python3
#
# [354] Russian Doll Envelopes
#

# @lc code=start
class Solution:
    def maxEnvelopes(self, envelopes: List[List[int]]) -> int:
        n = len(envelopes)
        # Sort first
        envelopes = sorted(envelopes, key=lambda x: (x[0], -x[1]))

        tail = [envelopes[0][1]]
        for i in range(1, n):
            e = envelopes[i][1]
            
            idx = bisect.bisect_left(tail, e)
            
            if idx == len(tail):
                tail.append(e)
            else:
                tail[idx] = e
        return len(tail)
# @lc code=end

