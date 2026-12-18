class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = []
        result = []
        for ch in s[::-1]:
            if ch.lower() in ['a','e','i','o','u']:
                vowels.append(ch)
        for ch in s:
            if ch.lower() in ['a','e','i','o','u']:
                result.append(vowels[0])
                vowels = vowels[1:]
            else:
                result.append(ch)
        return "".join(result)