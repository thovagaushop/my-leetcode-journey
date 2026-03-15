#
# @lc app=leetcode id=213 lang=python3
#
# [213] House Robber II
#

# @lc code=start
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return nums[0]
        def rob_child(arr: List[int]) -> int:
            n = len(arr)
            if n <= 1:
                return arr[0]
            
            dp = [0] * n
            dp[0], dp[1] = arr[0], max(arr[0], arr[1])
            
            for i in range(2, n):
                dp[i] = max(dp[i - 1], dp[i - 2] + arr[i])
            
            return dp[n - 1]
    
        return max(rob_child(nums[0:len(nums) - 1]), rob_child(nums[1:len(nums)]))
        
# @lc code=end

