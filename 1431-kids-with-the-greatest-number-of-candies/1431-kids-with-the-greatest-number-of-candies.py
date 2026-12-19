# [2, 3, 5, 1, 3], 3
# [true, true, false, false, ]
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        m = max(candies)
        for ind, i in enumerate(candies):
            if i + extraCandies >= m:
                candies[ind] = 1
            else:
                candies[ind] = 0
        return [bool(x) for x in candies]