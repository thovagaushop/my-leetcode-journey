#
# @lc app=leetcode id=3 lang=python3
#
# [3] Longest Substring Without Repeating Characters
#

# @lc code=start
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        characters = [0] * 128
        n = len(s)
        start, e = 0, 0
        counter = 0
        res = 0

        # for i in range(n):
        #     characters[ord(s[i])] += 1
        
        while e < n:
            char = s[e]

            # If character existed
            if characters[ord(char)] >= 1:
                counter += 1
                characters[ord(char)] += 1
            else:
                characters[ord(char)] += 1
            
            while counter > 0:
                char2 = s[start]
                if characters[ord(char2)] > 1: # means it is the duplicate character
                    counter -= 1
                    
                characters[ord(char2)] -= 1
                start += 1
            res = max(res, e - start + 1)
            e += 1

        return res
        # "abcabcbb"
# @lc code=end