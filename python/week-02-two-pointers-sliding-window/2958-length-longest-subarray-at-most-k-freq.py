# LC 2958 — Length of Longest Subarray With at Most K Frequency (Contest: WC 375 Q2)
#  https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/
# Pattern: Sliding window + hash map (frequency cap)
# Time limit: 45 min
#
# Given an integer array nums and an integer k, return the length of
# the longest subarray where every element appears at most k times.
#
# Example: nums = [1,2,3,1,2,3,1,2], k = 2 -> 6
# Example: nums = [1,2,1,2,1,2,1,2], k = 1 -> 2
# Example: nums = [5,5,5,5,5,5,5], k = 4 -> 4


class Solution:
    def maxSubarrayLength(self, nums: list[int], k: int) -> int:
        l = 0
        r = 0
        counts = {}
        ans = 0
        while r < len(nums):
            counts[nums[r]] = counts.get(nums[r], 0) + 1

            while counts[nums[r]] > k :
                counts[nums[l]] = counts.get(nums[l]) - 1
                l+=1
            ans = max(ans, r - l + 1)
            r+=1
        return ans


if __name__ == "__main__":
    sol = Solution()
    print(sol.maxSubarrayLength([1, 2, 3, 1, 2, 3, 1, 2], 2))  # 6
    print(sol.maxSubarrayLength([1, 2, 1, 2, 1, 2, 1, 2], 1))  # 2
    print(sol.maxSubarrayLength([5, 5, 5, 5, 5, 5, 5], 4))  # 4
