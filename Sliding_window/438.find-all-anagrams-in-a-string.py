#
# @lc app=leetcode id=438 lang=python3
#
# [438] Find All Anagrams in a String
#
# @lc code=start
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        map = {}
        n, m = len(s), len(p)
        
        for i in range(m):
            c = ord(p[i])
            map[c] = map.get(c, 0) + 1
        
        start, end = 0, 0
        counter, res = m, []
        while end < n:
            c = ord(s[end])
            
            if c in map:
                if map[c] > 0:
                    counter -= 1
                map[c] -= 1
                
            while counter == 0:
                c2 = ord(s[start])
                
                if c2 in map:
                    if map[c2] == 0:
                        counter += 1
                    map[c2] += 1
                
                if end - start + 1 == m:
                    res.append(start)
                start += 1
            end += 1
        return res
# @lc code=end