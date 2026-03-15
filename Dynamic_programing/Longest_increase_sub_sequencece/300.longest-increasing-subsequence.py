# @before-stub-for-debug-begin
from python3problem300 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=300 lang=python3
#
# [300] Longest Increasing Subsequence
#

# @lc code=start
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 1:
            return n
        
        dp = [1] * (n + 1)
        dp[0] = 1
        for i in range(0, n):
            for j in range(0, i):
                if nums[i] > nums[j]:
                    dp[i] = max(dp[i], dp[j] + 1)
                    
        ans = 0
        for i in range(n):
            ans = max(ans, dp[i])
        return ans
            # Not choose
            
# @lc code=end

