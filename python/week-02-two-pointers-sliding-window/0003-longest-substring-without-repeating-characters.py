# https://leetcode.com/problems/longest-substring-without-repeating-characters/
# Pattern: sliding window + hash set
# Time: O(n)  Space: O(min(n, charset))
# Solved: hint (debugging), 15 min

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        l = 0
        r = 0
        max_window = 0
        while r < len(s):
            while s[r] in char_set:
                char_set.remove(s[l])
                l += 1
            char_set.add(s[r])
            max_window = max(max_window, r - l + 1)
            r += 1
        return max_window
