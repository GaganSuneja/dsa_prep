# LC 2962 — Count Subarrays Where Max Element Appears at Least K Times
# https://leetcode.com/problems/count-subarrays-where-max-element-appears-at-least-k-times/
# Pattern: Sliding window — shrink until invalid, count += l (all starts before l are valid)
# Time: O(n), Space: O(1)
# Solved: saw-soln (counting trick), 10 min
# From: Weekly Contest 375 Q3


from typing import List


class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        count = 0
        l = 0
        r = 0

        max_element = max(nums)
        max_in_window_count = 0

        while r < len(nums):
            if nums[r] == max_element:
                max_in_window_count += 1

            while max_in_window_count >= k:
                if nums[l] == max_element:
                    max_in_window_count -= 1
                l += 1

            count += l
            r += 1
        return count
