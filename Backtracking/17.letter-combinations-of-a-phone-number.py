# @before-stub-for-debug-begin
from python3problem17 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=17 lang=python3
#
# [17] Letter Combinations of a Phone Number
#

# @lc code=start
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        memo = {}
        memo["2"] = "abc"
        memo["3"] = "def"
        memo["4"] = "ghi"
        memo["5"] = "jkl"
        memo["6"] = "mno"
        memo["7"] = "pqrs"
        memo["8"] = "tuv"
        memo["9"] = "wxyz"
        
        n = len(digits)
        res = []
        
        def backtrack(i, arr):
            if i >= n:
                temp = "".join(arr)
                res.append(temp)
                return
            
            digit = digits[i]
            strs = memo[digit]
                
            
            for j in range(len(strs)):
                arr.append(strs[j])
                backtrack(i + 1, arr)
                arr.pop()
            return
        
        backtrack(0, [])
        return res
        

# @lc code=end

