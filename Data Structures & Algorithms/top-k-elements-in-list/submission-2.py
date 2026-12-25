from operator import itemgetter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        lista = [[] for i in range(len(nums) + 1)]
        dicionario = {}
        resposta =[]

        for num in nums:
            dicionario[num] = dicionario.get(num, 0) + 1

        for valor in dicionario:
            lista[dicionario[valor]].append(valor)

        for j in range(len(lista) -1, 0, -1):
            if lista[j] != []:
                for i in lista[j]:
                    resposta.append(i)
            
                if len(resposta) == k:
                    return resposta

        
        