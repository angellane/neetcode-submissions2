class Solution:
    def isValid(self, s: str) -> bool:

        mapping = {')' : '(', ']' : '[', '}' : '{'}
        stack = []
        
        for c in s:
            if c == '(' or c == '{' or c == '[':
                stack.append(c)
            if c == '}' or c ==']' or c == ' )':
                stack.pop(-1)

        return True if not stack else False

        
        