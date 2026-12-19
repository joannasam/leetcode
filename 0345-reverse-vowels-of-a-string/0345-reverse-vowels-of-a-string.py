class Solution:
    def reverseVowels(self, s: str) -> str:

        # Brute Solution
        # vowels = []
        # result = []

        # Stack vowels in reverse string
        # for ch in s[::-1]:
        #     if ch.lower() in ['a','e','i','o','u']:
        #         vowels.append(ch)

        # If vowel, pop stack
        # for ch in s:
        #     if ch.lower() in ['a','e','i','o','u']:
        #         result.append(vowels[0])
        #         vowels = vowels[1:]
        #     else:
        #         result.append(ch)

        # Optimal Solution
        vowels = set("aeiouAEIOU")
        s = list(s)
        l, r  = 0, len(s)-1

        # Two pointers
        while (l<r):
            # If consonant, shift pointers
            if s[l] not in vowels:
                l += 1
            if s[r] not in vowels:
                r -= 1
            # If l and r both vowels, swap
            if s[l] in vowels and s[r] in vowels:
                s[l], s[r] = s[r], s[l]
                l += 1
                r -= 1
        return "".join(s)