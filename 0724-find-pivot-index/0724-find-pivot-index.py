class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        if sum(nums[1:])==0:
            return 0
        else:
            leftsum, rightsum, pivot = 0, 0, 0
            for i in range(1, len(nums)-1):
                leftsum = sum(nums[:i])
                rightsum = sum(nums[i+1:])
                if leftsum == rightsum:
                    return i
        if sum(nums[:-1])==0:
            return len(nums)-1
        else:
            return -1