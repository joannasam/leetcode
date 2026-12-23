class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s)>len(t):
            return False
        elif s == t or s in t or s == "":
            return True
        else:
            while s:
                if s[0] in t:
                    t = t[t.find(s[0])+1:]
                    s = s[1:]
                    print(t)
                    print(s)
                else: return False
            return True

