# @before-stub-for-debug-begin
from python3problem1049 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=1049 lang=python3
#
# [1049] Last Stone Weight II
#

# @lc code=start
class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        sum_total = sum(stones)
        total = sum_total // 2
        n = len(stones)
        dp = [False] * (total + 1)
        dp[0] = True

        for i in range(n):
            for j in range(total, stones[i] - 1, -1):
                dp[j] = dp[j] or dp[j - stones[i]]
                
        for i in range(total, -1, -1):
            if dp[i]:
                return sum_total - 2 * i
        return 0
# @lc code=end