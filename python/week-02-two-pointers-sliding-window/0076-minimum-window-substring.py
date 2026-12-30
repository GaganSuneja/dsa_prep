# LC 76 — Minimum Window Substring [Me,Ms]
# https://leetcode.com/problems/minimum-window-substring/
# Pattern: Sliding window + hash map (frequency matching)
# Time limit: 45 min (Hard)
#
# Given two strings s and t, return the minimum window substring of s
# such that every character in t (including duplicates) is included.
# Return "" if no such substring exists.
#
# Example: s = "ADOBECODEBANC", t = "ABC" -> "BANC"
# Example: s = "a", t = "a" -> "a"
# Example: s = "a", t = "aa" -> ""

from collections import Counter
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        l = 0
        r = 0
        required_counts = Counter(t)
        need = len(required_counts)
        have = 0
        seen = {}
        ans = ""
        if len(t) > len(s):
            return ""
        
        while r < len(s):
            seen[s[r]] = seen.get(s[r], 0) + 1
            if required_counts.get(s[r], 0) == seen.get(s[r]):
                have+=1
            
            while have == need:
                if ans == "" or r - l + 1 < len(ans):
                    ans = s[l:r+1]
                seen[s[l]] = seen[s[l]] - 1
                if seen[s[l]] < required_counts.get(s[l], 0) :
                    have-=1           
                l+=1
            r+=1
        return ans

if __name__ == "__main__":
    sol = Solution()
    print(sol.minWindow("ADOBECODEBANC", "ABC"))  # "BANC"
    print(sol.minWindow("a", "a"))  # "a"
    print(sol.minWindow("a", "aa"))  # ""
