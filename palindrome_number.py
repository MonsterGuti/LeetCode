
class Solution:
    def isPalindrome(self, x: int) -> bool:
        inversed_num = ''

        for num in str(x):
            inversed_num = num + inversed_num

        if str(x) == inversed_num:
            return True
        else:
            return False

print(Solution().isPalindrome(121))
