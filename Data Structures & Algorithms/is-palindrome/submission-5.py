class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = []
        for i in s:
            if i.isalnum():
                res.append(i)

        left = 0
        right = len(res) - 1
        while left <= right:
            if res[left].lower() != res[right].lower():
                return False
            
            left += 1
            right -= 1
        
        return True