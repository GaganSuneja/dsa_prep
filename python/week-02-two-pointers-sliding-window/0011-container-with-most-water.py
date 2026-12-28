# LC 11 — Container With Most Water
# https://leetcode.com/problems/container-with-most-water/
# Pattern: Two pointers inward — move the shorter wall (greedy)
# Time: O(n), Space: O(1)
# Solved: hint (had peek-ahead idea, got move-shorter-side from Claude), 3 min


class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        max_area = 0
        while l < r:
            area = min(height[l], height[r]) * (r - l)
            max_area = max(max_area, area)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return max_area
