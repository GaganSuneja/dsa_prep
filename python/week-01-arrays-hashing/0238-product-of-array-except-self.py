# https://leetcode.com/problems/product-of-array-except-self/
# Pattern: Prefix/suffix products
# Time: O(n) | Space: O(n) (O(1) extra with in-place suffix)
# Solved: saw solution

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        prefix = [1] * n
        for i in range(1, n):
            prefix[i] = prefix[i - 1] * nums[i - 1]
        suffix = [1] * n
        for i in range(n - 2, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i + 1]
        return [prefix[i] * suffix[i] for i in range(n)]
