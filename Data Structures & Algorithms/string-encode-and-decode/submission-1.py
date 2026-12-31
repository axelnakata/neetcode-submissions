class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for word in strs:
            temp = word + "#_"
            encoded_string = encoded_string + temp

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = s.split("#_")
        
        return decoded_strs[:len(decoded_strs)-1]
