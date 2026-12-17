# https://leetcode.com/problems/two-sum/
# Pattern: Hash map lookup
# Time: O(n) | Space: O(n)
# Solved: 10 min

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, value in enumerate(nums):
            if target - value in seen:
                return [seen[target - value], index]
            seen[value] = index
