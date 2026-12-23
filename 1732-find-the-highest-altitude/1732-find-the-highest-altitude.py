class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        # Solution
        altitudes = []
        alt = 0
        while gain:
            altitudes.append(alt)
            alt = alt + gain.pop(0)
        altitudes.append(alt)
        return max(altitudes)
