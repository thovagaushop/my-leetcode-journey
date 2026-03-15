# @before-stub-for-debug-begin
from python3problem309 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=309 lang=python3
#
# [309] Best Time to Buy and Sell Stock with Cooldown
#

# @lc code=start
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        hold = [0] * (n)
        not_hold = [0] * (n)
        
        hold[0] = -prices[0]
        not_hold[0] = 0
        
        for i in range(1, n):
            if i == 1:
                hold[i] = max(hold[0], -prices[i])
            else:
                hold[i] = max(hold[i-1], not_hold[i-2] - prices[i])
            not_hold[i] = max(not_hold[i - 1], hold[i - 1] + prices[i])
        return not_hold[n - 1]
    
# @lc code=end

