class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphnumeric = ''.join(filter(str.isalnum, s)).lower()

        return True if alphnumeric == alphnumeric[::-1] else False
        
        