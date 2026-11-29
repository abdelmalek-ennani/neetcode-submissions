class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = ["+", '-', '*', "/"]
        for i in tokens:
            if i in operators:
                
                left = stack.pop()
                right = stack.pop()

                if i == "+":
                    stack.append(right + left)
                elif i == "-":
                    stack.append(right - left)
                elif i == "*":
                    stack.append(right * left)
                elif i == "/":
                    stack.append(int(right/left))
            else:
                stack.append(int(i))
        
        return stack[0]