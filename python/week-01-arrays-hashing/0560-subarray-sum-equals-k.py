# https://leetcode.com/problems/subarray-sum-equals-k/
# Pattern: Prefix sum + hash map counting
# Time: O(n) | Space: O(n)
# Solved: saw solution

class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        count = 0
        currentSum = 0
        counts = {0: 1}
        for num in nums:
            currentSum += num
            count += counts.get(currentSum - k, 0)
            counts[currentSum] = counts.get(currentSum, 0) + 1
        return count
