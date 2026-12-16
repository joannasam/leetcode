class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        result = ""

        
        while (word1+word2 != "  "):
            # appending first character of each word
            result = result + word1[0] + word2[0]
            # slicing the word, if no characters remain - replacing with placeholder
            word1 = word1[1:] or " "
            word2 = word2[1:] or " "
            
        # returning without placeholder
        return result.replace(" ", "")