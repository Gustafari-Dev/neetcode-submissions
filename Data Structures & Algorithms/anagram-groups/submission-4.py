class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicionario = {}
        resultado = []

        for i, str in enumerate(strs):
            dicionario.setdefault(tuple(sorted(str)), []).append(str)

        resultado = list(dicionario.values())

        return resultado
