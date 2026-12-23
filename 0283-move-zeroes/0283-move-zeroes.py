class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        # only qualifying cases
        if not all(nums) or any(nums):
            i, moves, zeros = len(nums)-1, 0, nums.count(0)
            while (i>=0) and moves<zeros:
                if nums[i] == 0:
                    del nums[i]
                    nums.append(0)
                i -= 1