class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = ""
        if len(s) == 1:
            return 1

        if len(s) == 0:
            return 0
            
        n = 0
        for i in s:
            if i in seen:
                n = max(n, len(seen))
                if seen[-1] == i:
                    seen = i
                else:
                    seen = seen[seen.index(i)+1:]
                    seen += i
            else:
                seen += i
        
        return max(n, len(seen))


        