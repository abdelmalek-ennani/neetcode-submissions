class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        info = {
            '(': ')',
            '[': ']',
            '{': '}'
        }

        for i in s:
            if i in info.keys():
                stack.append(i)
                continue
            
            if not stack:
                return False
            
            if i != info[stack.pop()]:
                return False

        if stack:
            return False
            
        return True