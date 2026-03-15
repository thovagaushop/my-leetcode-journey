# @before-stub-for-debug-begin
from python3problem673 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=673 lang=python3
#
# [673] Number of Longest Increasing Subsequence
#

# @lc code=start
class Solution:
    def findNumberOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1] * n
        count = [1] * n
        
        for i in range(n):
            for j in range(i):
                if nums[j] < nums[i]:
                    if dp[j] + 1 > dp[i]:
                        dp[i] = dp[j] + 1
                        count[i] = 0
                    if dp[i] == dp[j] + 1:
                        count[i] += count[j]
        res = 0
        max_dp = max(dp)
        
        for i in range(n):
            if dp[i] == max_dp:
                res += count[i]
        return res
             
                
# @lc code=end

