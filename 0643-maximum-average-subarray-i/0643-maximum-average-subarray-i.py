class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if len(nums) == 0:
            return 0
        elif len(nums) == 1:
            return nums[0]
        else:
            maxsum = sum(nums[:k])
            sumi = maxsum
            for i in range(1, len(nums)-k+1):
                sumi -= nums[i-1]
                sumi += nums[i+k-1]
                if sumi > maxsum:
                    maxsum = sumi
            return maxsum/k