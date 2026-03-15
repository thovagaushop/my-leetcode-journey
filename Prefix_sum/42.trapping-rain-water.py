#
# @lc app=leetcode id=42 lang=python3
#
# [42] Trapping Rain Water
#

# @lc code=start
class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        prefix, suffix = [0] * (n + 1), [0] * (n + 1)

        for i in range(1, n):
            prefix[i] = max(prefix[i - 1], height[i - 1])

        for i in range(n - 2, -1, -1):
            suffix[i] = max(suffix[i + 1], height[i + 1])

        ans = 0
        for i in range(n):
            ans += max(min(prefix[i], suffix[i]) - height[i], 0)

        return ans

# @lc code=end

