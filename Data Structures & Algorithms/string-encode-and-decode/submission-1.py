class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_string = ''

        for s in strs:
            encode_string += s
            encode_string += '#2'
        
        return encode_string

    def decode(self, s: str) -> List[str]:
        decode_string = s.split('#2')
        decode_string.pop()

        return decode_string
