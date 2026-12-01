class Solution:
    def isPalindrome(self, s: str) -> bool:
        newstr = ''

        for char in s:
            if char.isalnum():
                newstr += char.lower()
        
        s = newstr
        
        for l in range(len(s)//2):
            r = len(s)-l-1
            if s[l] != s[r]:
                return False
        
        return True