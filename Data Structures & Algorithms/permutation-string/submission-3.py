class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_ln = len(s1)
        s2_ln = len(s2)
    
        if s1_ln > s2_ln:
            return False
        
        seen = Counter(s1)

        for i in range(s2_ln):
            if seen == Counter(s2[i:i+s1_ln]):
                 return True
        return False