class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicionario = {}
        resultado = []

        for i, str in enumerate(strs):
            dicionario.setdefault(tuple(sorted(str)), []).append(str)

        for i in dicionario:
            resultado.append(dicionario[i])

        return sorted(resultado, key=len)
