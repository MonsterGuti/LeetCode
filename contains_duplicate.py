class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        my_arr = set()
        for el in nums:
            if el in my_arr:
                return True
            my_arr.add(el)
        return False

print(Solution().containsDuplicate([1,2,3,1]))
