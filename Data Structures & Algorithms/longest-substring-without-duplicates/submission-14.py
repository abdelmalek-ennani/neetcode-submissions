class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = "" 
        n = 0
        for i in s:
            if i in seen:
                n = max(n, len(seen))
                seen = seen[seen.index(i)+1:]
                seen += i
            else:
                seen += i
        
        return max(n, len(seen))


        