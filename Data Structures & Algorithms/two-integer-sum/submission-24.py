class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for num in range(len(nums) - 1):
            for i in range(len(nums) - num - 1):
                total = nums[num] + nums[num+i+1]
                if total == target:
                    return [num, num+i+1]
        return [0, 0]
