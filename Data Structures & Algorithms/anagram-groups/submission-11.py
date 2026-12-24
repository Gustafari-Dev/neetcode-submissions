class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicionario = defaultdict(list)

        for s in strs:
            contagem = [0]*26

            for letra in s:
                contagem[ord(letra)-ord("a")] += 1

            dicionario[tuple(contagem)].append(s)

        return list(dicionario.values())
