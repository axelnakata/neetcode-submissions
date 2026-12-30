class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        variant = {"".join(sorted(word)): None for word in strs}
        for i, word in enumerate(variant):
            variant[word] = i
        
        res = [ [] for i in range(len(variant)) ]

        for word in strs:
            temp = "".join(sorted(word))

            res[variant.get(temp)].append(word)
            
        return sorted(res, key = len)