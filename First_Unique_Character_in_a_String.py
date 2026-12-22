class Solution:
    def firstUniqChar(self, s: str) -> int:
        my_dict = {}
        for char in s:
            my_dict[char] = my_dict.get(char, 0) + 1
        for index in range(len(s)):
            if my_dict[s[index]] == 1:
                return index
        else:
            return -1