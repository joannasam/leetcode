class Solution:
    def tribonacci(self, n: int) -> int:
        if n == 0:
            return 0
        elif n==1 or n==2:
            return 1
        else:
            a, b, c, = 0, 1, 1
            for i in range(n-2):
                trib = a + b + c
                a = b
                b = c
                c = trib
            return trib
        