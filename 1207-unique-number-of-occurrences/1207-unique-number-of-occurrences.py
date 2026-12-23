class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        num_occur = {}
        for i in set(arr):
            num_occur[arr.count(i)] = i

        print(num_occur)
        if len(num_occur) == len(set(arr)):
            return True
        else:
            return False