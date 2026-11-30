class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s_ln = len(s1)
    
        if s_ln > len(s2):
            return False
        
        seen = Counter(s1)

        for i in range(len(s2)):
            if seen == Counter(s2[i:i+s_ln]):
                 return True
        return False