# @before-stub-for-debug-begin
from python3problem152 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=152 lang=python3
#
# [152] Maximum Product Subarray
#

# @lc code=start
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)

        max_val = nums[0]
        min_val = nums[0]
        res = nums[0]
        
        for i in range(1, n):
            v3 = nums[i]
            v1 = max_val * v3
            v2 = min_val * v3
            
            max_val = max(v1, v2, v3)
            min_val = min(v1, v2, v3)
            
            res = max(res, max_val)
            
        return res
# @lc code=end

