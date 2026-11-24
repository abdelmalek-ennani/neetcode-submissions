class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return sorted(s) == sorted(t)
        return len(s) == len(t) and Counter(s) == Counter(t)
        
        # for i in s:
        #     if s.count(i) != t.count(i):
        #         return False
        # return True


        