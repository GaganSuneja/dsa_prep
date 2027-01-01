# LC 680 — Valid Palindrome II [Me]
# https://leetcode.com/problems/valid-palindrome-ii/
# Pattern: Two pointers
# Time limit: 15 min (Easy)
#
# Given a string s, return true if the string can be a palindrome
# after deleting at most one character from it.
#
# Example: s = "aba" -> true
# Example: s = "abca" -> true (remove 'b' or 'c')
# Example: s = "abc" -> false

class Solution:
    def validPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        result = True
        while l < r:
            if s[l] != s[r]:
                left_omit_string = self.is_palindrome(s, l+1, r)
                right_omit_string = self.is_palindrome(s, l, r-1)
                return left_omit_string or right_omit_string
            r-=1
            l+=1
        
        return result

    def is_palindrome(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l+=1
            r-=1
        return True

if __name__ == "__main__":
    sol = Solution()
    print(sol.validPalindrome("aba"))  # True
    print(sol.validPalindrome("abca"))  # True
    print(sol.validPalindrome("abc"))  # False
