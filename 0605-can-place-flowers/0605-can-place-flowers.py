class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        flowers = 0
        flowerbed.append(0)
        a, b, c = -1, 0 , 1
        while c < len(flowerbed):
            if flowerbed[a] + flowerbed[b] + flowerbed[c] == 0:
                flowerbed[b] = 1
                flowers += 1
            a += 1
            b += 1
            c += 1
        print(flowers)
        return True if n<=flowers else False


