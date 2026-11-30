class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s_ln = len(s1)
        # sum_f = sum(ord(char) for char in s1)
        flagged = False
        for i in range(len(s2)):
            if sorted(s1) == sorted(s2[i:i+s_ln]):
                flagged = True

        return flagged 