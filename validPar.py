"""Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:

Open brackets must be closed by the same type of brackets.
Open brackets must be closed in the correct order.
Every close bracket has a corresponding open bracket of the same type."""

class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return False
        index = dict()
        index['('] = ')'
        index['['] = ']'
        index['{'] = '}'


        stack = []
        for char in s:
            if char in index:
                stack.append(char)
            else:
                if not stack:
                    return False
                if index[stack.pop()] != char:
                    return False

        return not stack



s = "([])"
print(Solution().isValid(s))