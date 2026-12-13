class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        
        result = []
        # index = 0

        def backtrack(path, index):
            print(path)
            if index == len(nums):
                print("masuk")
                result.append(path[:])
                return
            
            path.append(nums[index])
            backtrack(path, index+1)
            path.pop()

            backtrack(path, index+1)

        backtrack([], 0)
        return result