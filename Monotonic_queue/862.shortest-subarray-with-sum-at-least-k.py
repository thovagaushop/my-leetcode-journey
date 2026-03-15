#
# @lc app=leetcode id=862 lang=python3
#
# [862] Shortest Subarray with Sum at Least K
#

# @lc code=start

from collections import deque

class Solution:
    def shortestSubarray(self, nums: List[int], k: int) -> int:
        
        n = len(nums)
        queue = deque()
        
        prefix = [0] * (n + 1)
        
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
            
        print("Prefix: ", prefix)
        res = float("INF")
        
        for i in range(n + 1):
            while queue and prefix[queue[-1]] > prefix[i]: queue.pop()
            while queue and prefix[queue[0]] <= prefix[i] - k:
               res = min(res, i - queue[0])
               queue.popleft() 
            
            queue.append(i)
        
        return res if res != float("INF") else -1
            
# @lc code=end

