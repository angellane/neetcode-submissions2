class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        #while the list is not empty, if it is a number append it to stack, if it is an operator, then pop the top from the stack 
        #essentially if the top of the stack is a number then we need to pop it, take the current thing in the list (the operator) and put it next to the popped number, then we can pop the next one from the stack again and then we can perform our calculation (x + y)
        res = 0
        stack = []
        for c in tokens:
            if c == '+':
                stack.append(stack.pop() + stack.pop())
            elif c == '-':
                a, b = stack.pop(), stack.pop()
                stack.append(b - a)
            elif c == '*':
                stack.append(stack.pop() * stack.pop())
            elif c == '/':
                a, b = stack.pop(), stack.pop()
                stack.append(int(b / a))
            else:
                stack.append(int(c))

        return stack[-1]
        