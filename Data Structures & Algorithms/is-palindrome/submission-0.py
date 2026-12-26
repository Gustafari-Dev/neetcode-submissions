import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        texto_limpo = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
        final = len(texto_limpo) - 1
        inicio = 0

        for i in range(len(texto_limpo)):
            if texto_limpo[inicio] != texto_limpo[final]:
                return False
            
            final -= 1
            inicio += 1

        return True
        