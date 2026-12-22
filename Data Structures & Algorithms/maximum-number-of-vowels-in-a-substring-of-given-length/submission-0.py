class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = ("a", "e", "i", "o", "u")
        
        res = 0
        curr = 0

        # initialize window
        for i in s[:k]:
            if i in vowels:
                curr += 1

        res = max(res, curr)

        if res == k:
            return res
        
        # continue sliding
        for i in range(k, len(s)):
            old = s[i-k]

            if old in vowels:
                curr -= 1
            
            if s[i] in vowels:
                curr += 1
            
            res = max(res, curr)

            if res == k:
                return res
        
        return res
