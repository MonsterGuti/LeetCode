class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        majority_times = len(nums) // 2 + 1
        my_dict = {}
        for num in nums:
            if num in my_dict:
                my_dict[num] += 1
            else:
                my_dict[num] = 1
        for num, count in my_dict.items():
            if count >= majority_times:
                return num

