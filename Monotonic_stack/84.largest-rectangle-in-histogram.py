#
# @lc app=leetcode id=84 lang=python3
#
# [84] Largest Rectangle in Histogram
#

# @lc code=start
class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        preSmaller, neSmaller = [-1] * n, [n] * n
        stack = []

        for i in range(n):
            while stack and heights[stack[-1]] > heights[i]:
                temp = stack.pop()
                neSmaller[temp] = i

            if stack:
                preSmaller[i] = stack[-1]
            
            stack.append(i)
        ans = 0
        for i in range(n):
            height = heights[i]

            width = neSmaller[i] - preSmaller[i] - 1
            ans = max(ans, height * width)

        return ans
# @lc code=end

