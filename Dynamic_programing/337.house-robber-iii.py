# @before-stub-for-debug-begin
from python3problem337 import *
from typing import *
# @before-stub-for-debug-end

#
# @lc app=leetcode id=337 lang=python3
#
# [337] House Robber III
#

# @lc code=start
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        map = {}
        def recursive(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            
            if node in map:
                return map[node]
            
            # If choice
            choice = node.val 
            choice += recursive(node.left.left) if node.left is not None else 0
            choice += recursive(node.left.right) if node.left is not None else 0
            choice += recursive(node.right.right) if node.right is not None else 0
            choice += recursive(node.right.left) if node.right is not None else 0
            
            # If not choice
            not_choice = recursive(node.left) + recursive(node.right)
            
            # Choice or not choice
            res = max(choice, not_choice)
            map[node] = res
            return res
        
        return recursive(root)
# @lc code=end

