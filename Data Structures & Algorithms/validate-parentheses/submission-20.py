class Solution:
    def isValid(self, s: str) -> bool:

        mapping = {')' : '(', ']' : '[', '}' : '{'}
        stack = []
        
        for c in s:
            if stack and stack[-1] == mapping[c]:
                return True
        return True if not stack else False

        
        