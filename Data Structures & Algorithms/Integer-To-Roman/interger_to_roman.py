class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        info = {
            1000 : "M",
            900: "CM",
            500: "D",
            400: "CD",
            100: "C",
            90: "XC",
            50 : "L",
            40: "XL",
            10 : "X",
            9  : "IX",
            5 : "V",
            4: "IV",
            1 : "I"
        }

        g  = s
        res = ""
        while g:
            for i,v in info.items():
                if g >= i:
                   res += info[i]
                   g -= i

        return res
