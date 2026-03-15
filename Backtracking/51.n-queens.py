#
# @lc app=leetcode id=51 lang=python3
#
# [51] N-Queens
#

# @lc code=start
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        ans = []
        board = [["." for _ in range(n)] for _ in range(n)]
        
        diag1 = set()
        diag2 = set()
        cols = set()
            
        def backtrack(i):
            if i >= n:
                ans.append(["".join(r) for r in board])
                return
            
            for k in range(n):
                if k in cols or i - k in diag1 or i + k in diag2:
                    continue
                cols.add(k)
                diag1.add(i - k)
                diag2.add(i + k)
                board[i][k] = "Q"

                backtrack(i + 1)
                
                cols.remove(k)
                diag1.remove(i - k)
                diag2.remove(i + k)
                board[i][k] = "."
        backtrack(0)
        return ans
# @lc code=end

