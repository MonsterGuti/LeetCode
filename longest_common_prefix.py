class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = ""
        for i in range(len(strs[0])):
            is_found = True
            for j in range(1, len(strs)):
                if i >= len(strs[j]):
                    is_found = False
                    break
                if strs[0][i] != strs[j][i]:
                    is_found = False
                    break
            if is_found:
                prefix += strs[0][i]
            else:
                return prefix
        return prefix