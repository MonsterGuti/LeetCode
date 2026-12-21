class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        returned_list = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):
            returned_list[i] *= prefix
            prefix *= nums[i]
        sufix = 1
        for i in range(len(nums) - 1, -1, -1):
            returned_list[i] *= sufix
            sufix *= nums[i]

        return returned_list