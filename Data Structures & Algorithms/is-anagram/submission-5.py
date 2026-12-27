class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            letter = list(s)
            for i in range(len(t)):
                if t[i] in letter:
                    letter.remove(t[i])
                else:
                    return False
            return True
        else:
            return False
