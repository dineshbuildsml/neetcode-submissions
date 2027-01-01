
class Solution:
    def validPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            if s[left] == s[right]:
                left += 1
                right -= 1
            else:
                l = left + 1
                r = right
                valid1 = True

                while l < r:
                    if s[l] != s[r]:
                        valid1 = False
                        break
                    l += 1
                    r -= 1

                if valid1:
                    return True

                l = left
                r = right - 1
                valid2 = True

                while l < r:
                    if s[l] != s[r]:
                        valid2 = False
                        break
                    l += 1
                    r -= 1

                return valid2

        return True
    