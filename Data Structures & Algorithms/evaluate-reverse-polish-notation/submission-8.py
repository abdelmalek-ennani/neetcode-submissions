class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", '-', '*', "/"]
        for i in tokens:
            if i in operators:
                if i == "+":
                    stack.append(int(stack.pop()) + int(stack.pop()))
                elif i == "-":
                    f = int(stack.pop())
                    l = int(stack.pop())
                    stack.append(l - f)
                elif i == "*":
                    stack.append(int(stack.pop()) * int(stack.pop()))
                elif i == "/":
                    f = int(stack.pop())
                    l = int(stack.pop())
                    if f == 0 or l == 0:
                       stack.append(0)
                    else:
                        stack.append(int(l/f))
            else:
                stack.append(int(i))
        
        return stack[0]