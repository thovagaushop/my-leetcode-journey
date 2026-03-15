#
# @lc app=leetcode id=62 lang=python3
#
# [62] Unique Paths
#

# @lc code=start
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @cache
        def path(i, j):
            if i == m:
                return 1
            
            if j == n:
                return 1
            
            return path(i + 1, j) + path(i, j + 1)
    
        return path(1, 1)
        
# @lc code=end

