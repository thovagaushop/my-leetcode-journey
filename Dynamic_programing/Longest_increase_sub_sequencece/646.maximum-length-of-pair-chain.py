# @before-stub-for-debug-begin
from python3problem646 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=646 lang=python3
#
# [646] Maximum Length of Pair Chain
#

# @lc code=start
class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        n = len(pairs)
        
        dp = [1] * n
        pairs = sorted(pairs, key=lambda x: x[0])
        
        for i in range(n):
            for j in range(i):
                if pairs[i][0] > pairs[j][1]:
                    dp[i] = max(dp[j] + 1, dp[i])
                    
        res = 0
        for i in range(n):
            res = max(res, dp[i])
            
        return res
# @lc code=end