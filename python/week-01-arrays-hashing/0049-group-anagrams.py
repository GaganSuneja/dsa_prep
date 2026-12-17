# https://leetcode.com/problems/group-anagrams/
# Pattern: Hash map with frequency-tuple key
# Time: O(n·k) | Space: O(n·k) where k = avg word length
# Solved: 15 min (saw solution)

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = defaultdict(list)
        for word in strs:
            counts = [0] * 26
            for char in word:
                counts[ord(char) - ord('a')] += 1
            groups[tuple(counts)].append(word)
        return list(groups.values())
