# LC 42 — Trapping Rain Water (REDO — two-pointer O(1) space version)
# https://leetcode.com/problems/trapping-rain-water/
# Pattern: Two pointers inward, track left_max and right_max
# Time limit: 60 min
#
# You solved this with prefix/suffix arrays (O(n) space).
# Now try the two-pointer version: process the shorter side,
# because that side's max determines the water level.
#
# Example: [0,1,0,2,1,0,1,3,2,1,2,1] -> 6


class Solution:
    def trap(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1
        left_max = 0
        right_max = 0
        total = 0
        while l < r:
            left_max = max(left_max, height[l])
            right_max = max(right_max, height[r])

            if height[r] > height[l]:
                total += left_max-height[l]
                l+=1
            else:
                total += right_max - height[r]
                r-=1

        return total
        

if __name__ == "__main__":
    sol = Solution()
    print(sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))  # 6
    print(sol.trap([4, 2, 0, 3, 2, 5]))  # 9
