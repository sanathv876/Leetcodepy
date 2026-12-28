"""
A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters,
it reads the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_s = ""
        for char in s:
            if not char.isalnum():
                continue
            else:
                clean_s += char.lower()


        return self.checkPalindrome(clean_s)

    def checkPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s) - 1
        while i < j:
            if s[i] != s[j]:
                return False
            i+=1
            j-=1
        return True



s = "A man, a plan, a canal: Panama"
print(Solution().isPalindrome(s))
s2 = "race a car"
print(Solution().isPalindrome(s2))
s3 = " "
print(Solution().isPalindrome(s3))