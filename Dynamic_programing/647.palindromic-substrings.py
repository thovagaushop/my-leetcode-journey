# @before-stub-for-debug-begin
from python3problem647 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=647 lang=python3
#
# [647] Palindromic Substrings
#

# @lc code=start
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        
        dp = [[False] *n for _ in range(n)]
        ans = 0
        
        for i in range(n):
            dp[i][i] = True
            ans += 1
        for length in range(2, n + 1):
            for i in range(0, n - length + 1):
                j = i + length - 1
                if s[j] == s[i] and (dp[i + 1][j - 1] or length <= 2):
                    dp[i][j] = True
                    ans += 1  
        return ans
# @lc code=end

