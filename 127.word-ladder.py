# @before-stub-for-debug-begin
from python3problem127 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=127 lang=python3
#
# [127] Word Ladder
#

# @lc code=start
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        adj = defaultDict(list)

        adj["cat"] = ["bat", "bag"]
        adj["bat"] = ["cat", "bag"]
        adj["bag"] = ["bat", "dag"]
        adj["dag"] = ["sag"]
        adj["dot"] = []

        def dfs(nod)
# @lc code=end

