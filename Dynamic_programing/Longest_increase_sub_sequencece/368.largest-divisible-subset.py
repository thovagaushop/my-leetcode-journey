# @before-stub-for-debug-begin
from python3problem368 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=368 lang=python3
#
# [368] Largest Divisible Subset
#

# @lc code=start
class Solution:
    def largestDivisibleSubset(self, nums: List[int]) -> List[int]:
        n = len(nums)
        nums.sort()
        
        dp = [(0, [])] * n
        
        for i in range(n):
            dp[i] = (1, [nums[i]])
        
        for i in range(n):
            for j in range(i):
                if nums[i] % nums[j] == 0:
                    # dp[i][0] = max(dp[j] + 1, dp[i]) 
                    if dp[i][0] < dp[j][0] + 1:
                        temp = dp[j][1].copy()
                        temp.append(nums[i])
                        dp[i] = (dp[j][0] + 1, temp)
                        
        ans = 0
        res = []
        
        for i in range(n):
            if ans < dp[i][0]:
                ans = dp[i][0]
                res = dp[i][1]
        return res
        
# @lc code=end

