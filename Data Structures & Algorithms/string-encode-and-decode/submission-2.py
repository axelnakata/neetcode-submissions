class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for word in strs:
            temp = str(len(word)) + "#" + word
            encoded_string = encoded_string + temp

        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strs = []
        i = 0
        
        while i < len(s):
            j = i

            # keep going
            while s[j] != "#":
                j += 1
            
            # if already found '#'
            # parse the string into int
            length = int(s[i:j])

            decoded_strs.append(s[j+1 : j+1+length])

            i = j + 1 + length

        return decoded_strs
