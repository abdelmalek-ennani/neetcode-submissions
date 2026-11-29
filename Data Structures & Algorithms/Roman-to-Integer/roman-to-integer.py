class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        info = {
                "M": 1000, "CM": 900,
                "D": 500, "CD": 400,
                "C": 100, "XC": 90,
                "L": 50, "XL": 40,
                "X": 10, "IX": 9,
                "V": 5, "IV": 4,
                "I": 1
            }

        res = 0

        while s:
            for k, v in info.items():
                if s.startswith(k):
                    res += v
                    s = s[len(k):]
                    break

        return res
