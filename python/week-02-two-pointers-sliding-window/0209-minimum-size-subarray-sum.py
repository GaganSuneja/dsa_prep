# LC 209 — Minimum Size Subarray Sum
# https://leetcode.com/problems/minimum-size-subarray-sum/
# Pattern: Sliding window — expand right, shrink left while sum >= target, track min length
# Time: O(n), Space: O(1)
# Solved: yes (70% own, debugged init bug), 8 min, in-limit


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        window_length = len(nums) + 1
        window_sum = 0
        r = 0
        l = 0
        while r < len(nums):
            window_sum += nums[r]

            while window_sum >= target:
                window_length = min(window_length, r - l + 1)
                window_sum -= nums[l]
                l += 1

            r += 1

        return 0 if window_length == len(nums) + 1 else window_length
