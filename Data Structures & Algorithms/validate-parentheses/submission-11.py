class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openings = ['(','[','{']
        info = {
            '(': ')',
            '[': ']',
            '{': '}'
        }
        if len(s) == 1:
            return False

        for i in s:
            if i in openings:
                stack.append(i)
                continue
            
            if not stack:
                return False
            
            if i != info[stack.pop()]:
                return False

        if stack:
            return False
            
        return True