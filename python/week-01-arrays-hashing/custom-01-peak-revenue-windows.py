# Custom OA: Peak Revenue Windows (Amazon OA style)
# Pattern: sliding window sum, compare to average
# Time: O(n) | Space: O(n)
# Solved: 5 min, 2 small bugs fixed

class Solution:
    def peakRevenueWindows(self, nums: list[int], k: int) -> int:
        window_subarray = []
        windowSum = 0
        totalSum = 0
        for i in range(0, k):
            windowSum += nums[i]

        window_subarray.append(windowSum)
        totalSum += windowSum
        j = 0
        for i in range(k, len(nums)):
            windowSum += nums[i]
            windowSum -= nums[j]
            j += 1
            totalSum += windowSum
            window_subarray.append(windowSum)

        avg = totalSum / len(window_subarray)
        count = 0
        for s in window_subarray:
            count += 1 if s > avg else 0

        return count
