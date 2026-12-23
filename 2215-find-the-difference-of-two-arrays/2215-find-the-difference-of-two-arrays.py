class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        answer = []
        answer.append(list(set(nums1)-set(nums2)))
        answer.append(list(set(nums2)-set(nums1)))
        return answer