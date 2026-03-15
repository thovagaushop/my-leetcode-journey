#
# @lc app=leetcode id=239 lang=python3
#
# [239] Sliding Window Maximum
#

# @lc code=start
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        queue = deque()
        res = []
        
        n = len(nums)
        for i in range(n):
            while queue and nums[queue[-1]] <= nums[i]:
                temp = queue.pop()
                
            queue.append(i)
            
            if i + 1 >= k:
                res.append(nums[queue[0]])
                if i - k + 1 >= queue[0]:
                    queue.popleft()
        return res
            
            
# @lc code=end

