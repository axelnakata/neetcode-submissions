class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}

        maxLen = 0
        left = -1

        for i, c in enumerate(s):
            if c in seen:
                left = max(left, seen[c])

            seen[c] = i
            maxLen = max(maxLen, i - left)

        return maxLen