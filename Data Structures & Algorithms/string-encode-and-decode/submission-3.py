class Solution:

    def encode(self, strs: List[str]) -> str:
        lista = []

        for s in strs:
            lista.append(f"{len(s)}#{s}")
            
        encode_string = "".join(lista)
        return encode_string

    def decode(self, s: str) -> List[str]:
        i = 0
        decode_string = []

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            tamanho = int(s[i:j])
            decode_string.append(s[j+1:j+1+tamanho])
            i = j+1+tamanho

        return decode_string

