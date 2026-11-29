class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Using a copy of cleaned-up copy of the string
        # res = []
        # s = s.lower()
        # for i in s:
        #     if i.isalnum():
        #         res.append(i)

        # left = 0
        # right = len(s) - 1
        # while left <= right:
        #     if res[left] != res[right]:
        #         return False
            
        #     left += 1
        #     right -= 1



        # Using S directly
        # here no copy of whole s while converting to lower
        # No extra space for res, directly on s
        left = 0
        right = len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
                continue
            if not s[right].isalnum():
                right -= 1
                continue
            
            if s[left].lower() != s[right].lower():
                return False
            

            left += 1
            right -= 1

        return True

      