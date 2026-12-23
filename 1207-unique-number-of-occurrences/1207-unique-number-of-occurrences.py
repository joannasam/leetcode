class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        num_occur = []
        for i in arr:
            num_occur.append(arr.count(i))
        if len(set(num_occur)) == len(set(arr)):
            return True
        else:
            return False
        