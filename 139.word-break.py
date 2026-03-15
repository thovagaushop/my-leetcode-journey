# @before-stub-for-debug-begin
from python3problem139 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=139 lang=python3
#
# [139] Word Break
#

# @lc code=start
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        existed = set()
        for word in wordDict:
            existed.add(word)

        dp = [False] * (n + 1)
        dp[0] = True

        for i in range(1, n + 1):
            for j in range(0, i):
                sub = s[j:i]
                if dp[j] and sub in existed:
                    dp[i] = True

        print("dp: ", dp)
        return dp[n]
# @lc code=end

