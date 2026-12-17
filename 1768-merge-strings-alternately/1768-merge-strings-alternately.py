class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        res, i, m, n = "", 0, len(word1), len(word2)
        while (i<m or i<n):
            if (i<m):
                res = res + word1[i]
            if (i<n):
                res = res + word2[i]
            i = i+1
        return res
