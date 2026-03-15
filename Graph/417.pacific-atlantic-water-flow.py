# @before-stub-for-debug-begin
from python3problem417 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=417 lang=python3
#
# [417] Pacific Atlantic Water Flow
#

# @lc code=start
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
        
        m, n = len(heights), len(heights[0])
        res = []
        pacific = set()
        atlantic = set()
        
        def dfs(r, c, isPacific):
            if isPacific and (r, c) in pacific:
                return

            if isPacific is False and (r, c) in atlantic:
                return
            
            if isPacific is False and (r, c) in pacific:
                res.append([r, c])
                
            if isPacific:
                pacific.add((r, c))
            else:
                atlantic.add((r, c))
            for dx, dy in directions:
                x, y = r + dx, c + dy
                if 0 <= x < m and 0 <= y < n and heights[x][y] >= heights[r][c]:
                    dfs(x, y, isPacific)
        
        # Pacific first
        for i in range(m):
            dfs(i, 0, True)

        for j in range(n):
            dfs(0, j, True)
            
        # Atlantic second
        for i in range(m):
            dfs(i, n - 1, False)
            
        for j in range(n):
            dfs(m - 1, j, False)
            
        temp = res
        return temp
            
        
            
# @lc code=end

