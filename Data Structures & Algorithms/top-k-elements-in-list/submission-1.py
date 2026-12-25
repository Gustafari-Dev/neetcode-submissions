from operator import itemgetter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicionario = {}
        resultado = []

        for num in nums:
            dicionario[num] = dicionario.get(num, 0) + 1

        ordenado = dict(sorted(dicionario.items(), key=itemgetter(1), reverse=True))

        for i in ordenado:
            resultado.append(i)
            if len(resultado) == k:
                return resultado

        
        