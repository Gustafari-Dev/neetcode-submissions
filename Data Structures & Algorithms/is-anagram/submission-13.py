import math
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            palavra = {}

            for i in range(len(s)):
                palavra[s[i]] = palavra.get(s[i], 0) + 1
                palavra[t[i]] = palavra.get(t[i], 0) - 1

            for i in palavra:
                if palavra[i] != 0:
                    return False

            return True


        