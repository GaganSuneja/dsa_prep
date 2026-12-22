# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# Pattern: single-pass min tracking
# Time: O(n) | Space: O(1)
# Solved: 5 min, first submit

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        profit = 0
        minPrice = prices[0]
        for i in range(1, len(prices)):
            if prices[i] < minPrice:
                minPrice = prices[i]
            if prices[i] - minPrice > profit:
                profit = prices[i] - minPrice
        return profit
