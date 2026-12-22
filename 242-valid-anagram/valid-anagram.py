class Solution:
    def isAnagram(self, s, t):

        if len(s) != len(t):
            return False
        count=[0]*26
        for i in range(len(s)):
            count[ord(s[i])-ord('a')] +=1
            count[ord(t[i])-ord('a')] -=1
        for num in count:
            if num != 0:
                return False
        return True