import string
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s=s.lower()
        remov = string.punctuation + string.whitespace
        tab = str.maketrans("","",remov)
        s = s.translate(tab)
        n=len(s)
        for i in range (0,n):
            if s[i] != s[n-i-1]:
                return False
        return True

