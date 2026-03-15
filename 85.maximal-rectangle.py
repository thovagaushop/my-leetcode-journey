# @before-stub-for-debug-begin
from python3problem85 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=85 lang=python3
#
# [85] Maximal Rectangle
#

# @lc code=start
class Solution:
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        n, m = len(matrix), len(matrix[0])
        
        one_d = [0] * m
        res = 0
        
        for i in range(n):
            for j in range(m):
                if matrix[i][j] == '1':
                    one_d[j] += 1
                else:
                    one_d[j] = 0
        
            stack = []
            pre, ne = [-1] * m, [m] * m
    
            for k in range(m):
                while stack and one_d[stack[-1]] >= one_d[k]:
                    temp = stack.pop()
                    ne[temp] = k
                    
                if stack:
                    pre[k] = stack[-1]    
                stack.append(k)
            for k in range(m):
                width = ne[k] - pre[k] - 1
                height = one_d[k]
                res = max(res, width * height)
        return res
        
# @lc code=end

