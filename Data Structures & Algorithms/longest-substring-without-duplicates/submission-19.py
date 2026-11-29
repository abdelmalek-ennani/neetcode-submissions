class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # seen = "" 
        # n = 0
        
        # for char in s:
        #     if char in seen:
        #         n = max(n, len(seen))
        #         seen = seen[seen.index(char)+1:]

        #     seen += char
        
        # return max(n, len(seen))

        seen = {}
        left = 0
        max_length = 0

        for right, char in enumerate(s):
            if char in seen and seen[char] >= left:
                left = seen[char] + 1

            seen[char] = right
            max_length = max(max_length, right - left + 1)

        return max_length

        