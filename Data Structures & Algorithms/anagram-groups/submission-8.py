class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicionario = {}
        resultado = []

        for s in strs:
            contagem = [0]*26

            for letra in s:
                contagem[ord(letra)-ord("a")] += 1

            dicionario.setdefault(tuple(contagem), []).append(s)

        resultado = list(dicionario.values())

        return resultado
