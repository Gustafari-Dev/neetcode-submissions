class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicionario = {}
        resultado = []


        for s in strs:
            dicionario.setdefault(tuple(sorted(s)), []).append(s)

        resultado = list(dicionario.values())

        return resultado
