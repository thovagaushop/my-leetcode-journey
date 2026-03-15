#
# @lc app=leetcode id=76 lang=python3
#
# [76] Minimum Window Substring
#

# @lc code=start
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        n, m = len(s), len(t)
        chars = [0] * 128

        for i in range(m):
            char = t[i]
            chars[ord(char)] += 1
        
        start, end = 0, 0
        counter = 0
        minStart, minLen = 0, float("INF")

        while end < n:
            char = s[end]
            
            if chars[ord(char)] > 0:
                counter += 1
            chars[ord(char)] -= 1
            
            while counter >= m:
                if minLen > end - start + 1:
                    minLen = end - start + 1
                    minStart = start
                char2 = s[start]
                if chars[ord(char2)] == 0:
                    counter -= 1
                chars[ord(char2)] += 1
                start += 1
            end += 1
        return s[minStart:minStart + minLen] if minLen != float("INF") else ""
        
        # "ADOBECODEBANC"
        # "ABC"
# @lc code=end

