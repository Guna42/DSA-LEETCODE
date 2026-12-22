class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        for c in alphabet:
            if s.count(c) != t.count(c):
                return False
        return True