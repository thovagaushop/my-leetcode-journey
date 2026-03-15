#
# @lc app=leetcode id=518 lang=python3
#
# [518] Coin Change II
#

# @lc code=start
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        n = len(coins)
        
        @cache
        def recur(i, cur):
            if cur == amount:
                return 1

            if i >= n and cur != amount:
                return 0
            
            if cur > amount:
                return 0

            return recur(i, cur + coins[i]) + recur(i + 1, cur)
        return recur(0, 0)
# @lc code=end

