class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = "" 
        n = 0
        
        for char in s:
            if char in seen:
                n = max(n, len(seen))
                seen = seen[seen.index(char)+1:]

            seen += char
        
        return max(n, len(seen))


        