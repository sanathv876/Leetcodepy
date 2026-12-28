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

        stack = [s[0]]
        length = len(s)
        i = 1 #s
        j = 0 #stack
        while i < length or j > 0:
            if s[i] in index:
                stack.append(s[i])
                j+=1
            else:
                if s[i] == index[stack[j]]:
                    stack.pop()
                    j-=1

            i+=1







        if stack:
            return False
        else:
            return True


s = "([])"
print(Solution().isValid(s))