#
# @lc app=leetcode id=714 lang=python3
#
# [714] Best Time to Buy and Sell Stock with Transaction Fee
#

# @lc code=start
class Solution:
    def maxProfit(self, prices: List[int], fee: int) -> int:
        n = len(prices)
        
        hold = [0] * n
        not_hold = [0] * n
        hold[0] = -prices[0]
        
        for i in range(1, n):
            hold[i] = max(hold[i - 1], not_hold[i - 1] - prices[i])
            not_hold[i] = max(not_hold[i - 1], hold[i - 1] + prices[i] -fee)
            
        return not_hold[n - 1]
# @lc code=end

