class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        num_occur = {}
        for i in set(arr):
            if arr.count(i) in num_occur:
                return False
            else:
                num_occur[arr.count(i)] = i
        return True