import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        final = len(s) - 1
        inicio = 0

        while inicio < final:

            while inicio < final and not s[inicio].isalnum():
                inicio += 1
            while inicio < final and not s[final].isalnum():
                final -= 1
            
            if s[inicio].lower() != s[final].lower():
                return False
            
            final -= 1
            inicio += 1

        return True
        