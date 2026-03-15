# @before-stub-for-debug-begin
from python3problem79 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=79 lang=python3
#
# [79] Word Search
#

# @lc code=start
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n, m = len(board), len(board[0])

        
        def check(i, j, k, memo: dict):
            if (i, j) in memo:
                return False
            
            print("i, j : ", i, j)
            
            if i >= n or j >= m or i < 0 or j < 0:
                return False
            
            if k >= len(word):
                return False
            
            if board[i][j] == word[k] and k == len(word) - 1:
                memo[(i, j)] = True
                return True
            elif board[i][j] == word[k]:
                memo[(i, j)] = True
                result = check(i, j + 1, k + 1, memo) or check(i + 1, j, k + 1, memo) or check(i - 1, j, k + 1, memo) or check(i, j - 1, k + 1, memo)
                if result == False:
                    del memo[(i, j)]
                return result
            else: return False
            
        for i in range(n):
            for j in range(m):
                if board[i][j] == word[0]:
                    if check(i, j, 0, {}):
                        return True

        return False
# @lc code=end