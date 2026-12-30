class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)

        for num in nums:
            seen[num] += 1
        
        res = sorted(seen, key = seen.get, reverse = True)
        
        return res[:k]