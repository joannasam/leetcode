class Solution(object):
    def gcdOfStrings(self, str1, str2):
        """
        :type str1: str
        :type str2: str
        :rtype: str
        """
        divisor = ""
        gcd = ""
        # tuple arranged in ascending length
        (shorter, longer) = (str1, str2) if len(str1) < len(str2) else (str2, str1)

        for i in shorter:
            divisor = divisor + i

            # finding longest substring of shorter string that modulos both to ""
            if (longer.replace(divisor, "")=="" and shorter.replace(divisor, "")==""):
                gcd = divisor
        
        return gcd