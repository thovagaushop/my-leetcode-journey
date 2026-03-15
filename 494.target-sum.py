# @before-stub-for-debug-begin
from python3problem494 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=494 lang=python3
#
# [494] Target Sum
#

# @lc code=start
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        
        dp = {}
        dp[0] = 1
        
        for x in nums:
            next = {}
            for sum, count in dp.items():
                next[sum + x] = next.get(sum + x, 0) + count
                next[sum - x] = next.get(sum - x, 0) + count
                
            dp = next
        return dp.get(target, 0)
                
            
# @lc code=end

