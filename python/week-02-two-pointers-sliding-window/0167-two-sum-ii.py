# LC 167 — Two Sum II (Input Array Is Sorted)
# https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
# Pattern: Two pointers on sorted array — shrink from the side that overshoots
# Time: O(n), Space: O(1)
# Solved: yes, 5 min, in-limit


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            sum = numbers[l] + numbers[r]
            if sum == target:
                return [l + 1, r + 1]
            elif sum > target:
                r -= 1
            else:
                l += 1

        return []
