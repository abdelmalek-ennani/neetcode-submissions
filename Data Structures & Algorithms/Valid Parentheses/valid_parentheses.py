class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2:  # odd length can never be balanced
            return False 

        stack = []
        pairs = {'(': ')', '[': ']', '{': '}'}

        for ch in s:
            if ch in pairs:
                stack.append(pairs[ch]) # opener: remember what must close it
            
            elif not stack or stack.pop() != ch:
                return False  # closer with nothing open, or wrong type

            
        return not stack # anything left open means invalid
