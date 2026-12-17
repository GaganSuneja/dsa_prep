# https://leetcode.com/problems/longest-consecutive-sequence/
# Pattern: Set lookup, only expand from sequence heads
# Time: O(n) | Space: O(n)
# Solved: by intuition

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        seen = set(nums)
        count = 0
        for num in nums:
            if num - 1 in seen:
                continue
            i = 1
            current_count = 1
            while num + i in seen:
                i += 1
                current_count += 1
            count = max(count, current_count)
        return count
