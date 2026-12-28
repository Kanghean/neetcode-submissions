class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [1] * n
        
        suffix = 1
        prefix = 1

        for i in range(n):
            res[i] *= suffix
            res[n - 1 - i] *= prefix

            suffix *= nums[i]
            prefix *= nums[n - 1 - i]

        
        return res