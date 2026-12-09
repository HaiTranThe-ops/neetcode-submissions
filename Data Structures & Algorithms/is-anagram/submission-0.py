class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        for c in s:
            if t.find(c) == -1:
                return False
            pos = t.find(c)
            t = t[:pos] + t[pos+1:]
        return True
    