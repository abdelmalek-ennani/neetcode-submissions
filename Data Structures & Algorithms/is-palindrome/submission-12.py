class Solution:
    def isPalindrome(self, s: str) -> bool:
        res = []
        s = s.lower()
        for i in s:
            if i.isalnum():
                res.append(i)

        left = 0
        right = len(s) - 1
        # Using a copy of cleaned-up copy of the string
        # while left <= right:
        #     if res[left] != res[right]:
        #         return False
            
        #     left += 1
        #     right -= 1

        # Using S directly
        while left <= right:
            if not s[left].isalnum():
                print(s[left])
                left += 1
                continue
            if not s[right].isalnum():
                print(s[right])
                right -= 1
                continue
            
            if s[left] != s[right]:
                return False
            

            left += 1
            right -= 1

        return True

      