# https://leetcode.com/problems/subarray-sums-divisible-by-k/
# Pattern: prefix sum mod K, count same-remainder pairs
# Time: O(n) | Space: O(K)
# Solved: 20 min, first submit

from typing import List
from collections import defaultdict

class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        prefix = 0
        count = 0
        remainder_count = defaultdict(int)
        remainder_count[0] = 1
        for num in nums:
            prefix += num
            rem = prefix % k
            count += remainder_count[rem]
            remainder_count[rem] += 1
        return count
