# [2, 3, 5, 1, 3], 3
# [true, true, false, false, ]
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        result = []
        m = max(candies)
        for i in candies:
            if i + extraCandies >= m:
                result.append(True)
            else:
                result.append(False)
        return result