# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:
class Solution:
    def guessNumber(self, n: int) -> int:
        l, u = 1, n
        m = ceil((u+l)/2)
        while guess(m) != 0:
            m = ceil((u+l)/2)
            if guess(m)<0:
                u = m-1
            else:
                l = m+1
        return m
