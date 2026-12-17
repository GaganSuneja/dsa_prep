# https://leetcode.com/problems/top-k-frequent-elements/
# Pattern: Min-heap of size k / bucket sort
# Time: O(n log k) heap | O(n) bucket | Space: O(n)
# Solved: saw solution

from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = Counter(nums)
        heap = []
        for num, freq in counts.items():
            heapq.heappush(heap, (freq, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [num for freq, num in heap]
