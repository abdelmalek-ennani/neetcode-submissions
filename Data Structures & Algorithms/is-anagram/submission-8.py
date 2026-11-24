class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return sorted(s) == sorted(t)
        if len(s) != len(t):
            return False

        if Counter(s) == Counter(t):
            return True

        for i in s:
            if s.count(i) != t.count(i):
                return False
        return True


        