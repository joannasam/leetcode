class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        # flowers that can be placed
        flowers, b = 0, 0
        flowerbed.append(0)
        while b+1 < len(flowerbed) and flowers < n:
            if flowerbed[b-1] + flowerbed[b] + flowerbed[b+1] == 0:
                flowerbed[b] = 1
                flowers += 1
            b += 1
        return True if n<=flowers else False


