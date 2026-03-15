#
# @lc app=leetcode id=42 lang=python3
#
# [42] Trapping Rain Water
#

# @lc code=start
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        stack = []
        ans = 0
        
        for i in range(n):
            while stack and height[stack[-1]] <= height[i]:
                temp = stack.pop()

                if stack:
                    h = min(height[stack[-1]], height[i]) - height[temp]
                    w = i - (stack[-1] + 1)
                    ans += h * w
            stack.append(i)
        return ans  
                    
# @lc code=end

