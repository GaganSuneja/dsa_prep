# LC 42 — Trapping Rain Water
# https://leetcode.com/problems/trapping-rain-water/
# Pattern: Prefix/suffix max arrays — water at i = min(max_left, max_right) - height[i]
# Time: O(n), Space: O(n)
# Also solvable with two pointers O(1) space — redo target


class Solution:
    def trap(self, heights: list[int]) -> int:
        max_prefix = [0] * len(heights)
        max_suffix = [0] * len(heights)
        water_trapped = 0

        if len(heights) == 1:
            return 0

        for i in range(1, len(heights)):
            max_prefix[i] = max(max_prefix[i - 1], heights[i - 1])

        for i in range(len(heights) - 2, -1, -1):
            max_suffix[i] = max(max_suffix[i + 1], heights[i + 1])

        for i in range(len(heights)):
            water_trapped += max(0, min(max_prefix[i], max_suffix[i]) - heights[i])

        return water_trapped
