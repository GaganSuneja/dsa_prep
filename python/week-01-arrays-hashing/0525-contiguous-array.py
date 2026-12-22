# https://leetcode.com/problems/contiguous-array/
# Pattern: prefix sum (0 -> -1), hash map first occurrence
# Time: O(n) | Space: O(n)
# Solved: 25 min, first submit

from typing import List

class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefixMap = {0: -1}
        prefix = 0
        maxlength = 0
        for i in range(0, len(nums)):
            prefix += -1 if nums[i] == 0 else 1
            if prefix in prefixMap:
                maxlength = max(maxlength, i - prefixMap[prefix])
            else:
                prefixMap[prefix] = i
        return maxlength
