class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        my_arr = []
        if len(nums1) < len(nums2):
            for num in nums1:
                if num in nums2 and num not in my_arr:
                    my_arr.append(num)
        else:
            for num in nums2:
                if num in nums1 and num not in my_arr:
                    my_arr.append(num)

        return my_arr