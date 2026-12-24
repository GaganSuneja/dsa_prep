# https://leetcode.com/problems/maximum-subarray/
# Pattern: Kadane's algorithm — extend or restart subarray
# Time: O(n) | Space: O(1)
# Solved: saw solution (redo scheduled)

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = nums[0]
        current = nums[0]
        for i in range(1, len(nums)):
            current = max(nums[i], current + nums[i])
            max_sum = max(max_sum, current)
        return max_sum
