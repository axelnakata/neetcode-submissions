class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        result, path = [], []
        valid = True
        index = 0
        nums.sort()
        
        def backtrack(path, index):
            nonlocal valid

            # base case
            if sum(path) == target:
                result.append(path[:])
                return
            
            # choices
            for i in range(index, len(nums)):

                # constraint
                if sum(path) > target:
                    valid = False
                    break
                
                path.append(nums[i])
                backtrack(path, i)
                path.pop()

                if not valid:
                    valid = True
                    break

        backtrack(path, index)

        return result