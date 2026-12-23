class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        if not (all(nums) or not any(nums)):
            i = len(nums)-1
            while (i>=0):
                if nums[i] == 0:
                    del nums[i]
                    nums.append(0)
                i -= 1