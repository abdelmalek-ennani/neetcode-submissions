class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", '-', '*', "/"]
        for i in tokens:
            if i in operators:
                f = stack.pop()
                l = stack.pop()
                if i == "+":
                    stack.append(l + f)
                elif i == "-":
                    stack.append(l - f)
                elif i == "*":
                    stack.append(l * f)
                elif i == "/":
                    stack.append(int(l/f))
            else:
                stack.append(int(i))
        
        return stack[0]