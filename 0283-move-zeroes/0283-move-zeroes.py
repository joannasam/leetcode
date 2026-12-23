class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        i = len(nums)-1
        while (i>=0):
            if nums[i] == 0:
                del nums[i]
                nums.append(0)
            i -= 1