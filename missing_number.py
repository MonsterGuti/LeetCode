class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        nums_len = len(nums)
        nums.sort()
        for i in range(nums_len):
            if nums[i] != i:
                return i
        else:
            return nums_len

print(Solution().missingNumber([9,6,4,2,3,5,7,0,1]))