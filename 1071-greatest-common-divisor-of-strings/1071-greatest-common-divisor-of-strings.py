from math import gcd
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # Optimal Solution
        # Verify that a common divisor string exists
        if str1 + str2 != str2 + str1:
            return ""

        # Extract the longest common divisor string
        return str1[:gcd(len(str1), len(str2))]