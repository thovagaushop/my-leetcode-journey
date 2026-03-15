#
# @lc app=leetcode id=4 lang=python3
#
# [4] Median of Two Sorted Arrays
#

# @lc code=start
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A, B = nums1, nums2
        
        if len(A) > len(B):
            A, B = B, A
            
        l, r = 0, len(A) - 1
        total = len(A) + len(B)
        
        while True:
            i = l + (r - l) // 2
            j = (total // 2) - i - 2
            
            Al = A[i] if i >= 0 else -float("INF")
            Bl = B[j] if j >= 0 else -float("INF")
            Ar = A[i + 1] if i + 1 < len(A) else float("INF")
            Br = B[j + 1] if j + 1 < len(B) else float("INF")
            
            if Al <= Br and Bl <= Ar:
                if total % 2:
                    return min(Ar, Br)
                return (max(Al, Bl) + min(Ar, Br)) / 2
            
            elif Al > Br:
                r = i - 1
            else:
                l = i + 1
        return -1
            
# @lc code=end

