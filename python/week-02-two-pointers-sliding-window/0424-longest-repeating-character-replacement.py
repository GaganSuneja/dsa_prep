# LC 424 — Longest Repeating Character Replacement [A]
# https://leetcode.com/problems/longest-repeating-character-replacement/
# Pattern: Sliding window
# Time limit: 45 min
#
# Given a string s and an integer k, you can choose any character and
# change it to any other uppercase English character at most k times.
# Return the length of the longest substring containing the same letter
# after performing at most k operations.
#
# Example: s = "ABAB", k = 2 -> 4
# Example: s = "AABABBA", k = 1 -> 4

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = {}
        l = 0
        r = 0
        ans = 0
        max_freq = 0
        while r < len(s):
            counts[s[r]] = counts.get(s[r], 0) + 1
            max_freq = max(max_freq, counts[s[r]])
            
            while r - l + 1 - max_freq > k:
                counts[s[l]] = counts[s[l]] - 1
                l+=1

            ans = max(ans, r - l + 1)
            r+=1
        return ans

if __name__ == "__main__":
    sol = Solution()
    print(sol.characterReplacement("ABAB", 2))  # 4
    print(sol.characterReplacement("AABABBA", 1))  # 4
