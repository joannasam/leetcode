class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        # tuple arranged in ascending length
        (shorter, longer) = (str1, str2) if len(str1) < len(str2) else (str2, str1)
        divisor = shorter
        # slicing shorter one character at a time and checking divisibility
        while divisor:
            if (longer.replace(divisor, "")=="" and shorter.replace(divisor, "")==""):
                break
            divisor = divisor[:-1]

        return divisor

        # for i in shorter:
        #     divisor = divisor + i

        #     if (longer.replace(divisor, "")=="" and shorter.replace(divisor, "")==""):
        #         gcd = divisor
        
        # return gcd