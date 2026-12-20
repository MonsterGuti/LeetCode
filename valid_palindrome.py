class Solution:
    def isPalindrome(self, s: str) -> bool:
        my_arr = []
        reversed_string = ""

        for char in s:
            if char.isalnum():
                my_arr.append(char.lower())

        for i in range(len(my_arr) - 1, -1, -1):
            reversed_string += my_arr[i]

        if "".join(my_arr) == reversed_string:
            return True

        return False