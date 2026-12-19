class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {"(": ")", "[": "]", "{": "}"}

        for char in s:
            if char in pairs:
                stack.append(char)
            else:
                if not stack:
                    return False

                if pairs[stack[-1]] == char:
                    stack.pop()
                else:
                    return False

        return len(stack) == 0

print(Solution().isValid("([])"))
