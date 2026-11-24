class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return sorted(s) == sorted(t)
        # return len(s) == len(t) and Counter(s) == Counter(t)

        if len(s) != len(t):
            return False

        # for i in s:
        #     if s.count(i) != t.count(i): # On(N2) it scan whole string for both s and t
        #         return False
        # return True

        counts = {}
        for c in s:
            counts[c] = counts.get(c, 0) + 1
            
        for c in t:
            if counts.get(c, 0) == 0:
                return False
            counts[c] -= 1
        return True



        