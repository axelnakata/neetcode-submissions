class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)

        # prefix
        pre = 1
        for i, value in enumerate(nums):
            res[i] = pre
            pre = pre * value
        
        # postfix
        post = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] = res[i] * post
            post = post * nums[i]
        
        return res