class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        variant = set(nums)
        maxLen = 0

        for num in variant:
            curr = num
            # valid start
            if curr - 1 not in variant:
                while curr + 1 in variant:
                    curr += 1
            
            maxLen = max(maxLen, curr - num + 1)
        
        return maxLen