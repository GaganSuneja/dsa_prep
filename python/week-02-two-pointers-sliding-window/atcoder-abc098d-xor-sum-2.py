# AtCoder ABC 098 D - Xor Sum 2
# https://atcoder.jp/contests/abc098/tasks/arc098_b
# Pattern: Two pointers — XOR <= SUM invariant, shrink when XOR != SUM
# Time: O(n), Space: O(1)


def xorSum2(nums: list[int]) -> int:
    l = 0
    curr_xor = 0
    curr_sum = 0
    count = 0

    for r in range(len(nums)):
        curr_xor ^= nums[r]
        curr_sum += nums[r]

        while curr_xor != curr_sum:
            curr_xor ^= nums[l]
            curr_sum -= nums[l]
            l += 1

        count += r - l + 1

    return count
