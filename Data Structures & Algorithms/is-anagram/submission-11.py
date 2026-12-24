import math
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        else:
            palavra1 = [math.sqrt(ord(n)) for n in s]
            palavra2 = [math.sqrt(ord(n)) for n in t]

            return sum(palavra1) == sum(palavra2)


        