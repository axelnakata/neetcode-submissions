class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums.sort()

        for num in range(len(nums) - 1):
            for i in range(len(nums) - num - 1):
                total = nums[num] + nums[num+i+1]
                # print(total)
                if total == target:
                    return [num, num+i+1]
                # elif total > target:
                #     break
        return [0, 0]
