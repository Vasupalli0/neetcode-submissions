class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        p = [0]*26

        for i in range(len(s)):
            p[ord(s[i]) - ord('a')]   += 1
            p[ord(t[i]) - ord('a')]  -= 1

        for a in p: 
            if a != 0:
                return False
        return True