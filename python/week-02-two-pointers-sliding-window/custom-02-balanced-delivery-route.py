# Custom OA: Balanced Delivery Route
# Pattern: Sliding window min-max range via monotonic deques
# Time: O(n), Space: O(k)
# Given delivery costs along a route, find the window of size k
# with the smallest difference between max and min cost.

from collections import deque


class Solution:
    def minimumDeliveryRoutesValue(self, nums: list[int], k: int) -> int:
        ans = float('inf')
        min_dequeue = deque()
        max_dequeue = deque()

        for i in range(len(nums)):
            # Front cleanup: remove indices outside window
            while max_dequeue and max_dequeue[0] <= i - k:
                max_dequeue.popleft()
            # Back cleanup: maintain decreasing order for max
            while max_dequeue and nums[max_dequeue[-1]] <= nums[i]:
                max_dequeue.pop()
            max_dequeue.append(i)

            while min_dequeue and min_dequeue[0] <= i - k:
                min_dequeue.popleft()
            # Back cleanup: maintain increasing order for min
            while min_dequeue and nums[min_dequeue[-1]] >= nums[i]:
                min_dequeue.pop()
            min_dequeue.append(i)

            if i >= k - 1:
                ans = min(ans, nums[max_dequeue[0]] - nums[min_dequeue[0]])

        return ans
