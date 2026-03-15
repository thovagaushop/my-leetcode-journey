# @before-stub-for-debug-begin
from python3problem131 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=131 lang=python3
#
# [131] Palindrome Partitioning
#

# @lc code=start
class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)
        res = []
        def dfs(start, end, tmp):
            if start == end:
                res.append(tmp[:])
            
            for i in range(start, end):
                cur = s[start:i + 1]
                if cur == cur[::-1]:
                    tmp.append(cur)
                    dfs(i + 1, end, tmp)
                    tmp.pop()
            return
        dfs(0, n, [])
        return res     
# @lc code=end

