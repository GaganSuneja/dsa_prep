# LC 438 — Find All Anagrams in a String
# https://leetcode.com/problems/find-all-anagrams-in-a-string/
# Pattern: Sliding window + frequency map
# Time limit: 45 min
#
# Given two strings s and p, return an array of all the start indices
# of p's anagrams in s. An anagram is a rearrangement of all letters.
#
# Example: s = "cbaebabacd", p = "abc" -> [0, 6]
# Example: s = "abab", p = "ab" -> [0, 1, 2]

from collections import Counter, defaultdict
class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        ans = []
        l = 0 
        r = 0
        counts = Counter(p)
        need = len(counts.keys())
        have = 0
        window = defaultdict(int)
        while r < len(s):
            window[s[r]] = window[s[r]] + 1
            if s[r] in counts and window[s[r]] == counts.get(s[r]):
                have+=1
            
            if r > len(p) - 1:
                if s[l] in counts and window[s[l]] == counts.get(s[l]):
                    have-=1
                window[s[l]] = window[s[l]] - 1
                l+=1
            
            if have == need:
                ans.append(l)
           
            r+=1
        
        return ans
        

if __name__ == "__main__":
    sol = Solution()
    print(sol.findAnagrams("cbaebabacd", "abc"))  # [0, 6]
    print(sol.findAnagrams("abab", "ababnb"))  # [0, 1, 2]
    print(sol.findAnagrams("abbbaa", "aab"))  # [0, 1, 2]

    
