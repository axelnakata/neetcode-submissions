class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        s = list(s)

        left = -1
        viol = 0
        seen = {}
        maxLen = 0

        for i in range(len(s)):
            if s[i] in seen:
                seen[s[i]] += 1
            else:
                seen[s[i]] = 1
            
            viol = (i - left) - max(seen.values())
            
            while viol > k:
                left += 1
                seen[s[left]] -= 1

                viol = (i - left) - max(seen.values())

            maxLen = max(maxLen, i - left)
        
        return maxLen
