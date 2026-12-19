class Solution():
    def mergeAlternately(self, word1, word2):
        # appending to an array is slightly more efficient
        res = []
        i = 0
        # one pointer solution
        while i < len(word1) or i < len(word2):
            if i < len(word1):
                res.append(word1[i])
            if i < len(word2):
                res.append(word2[i])
            i += 1
        return "".join(res)