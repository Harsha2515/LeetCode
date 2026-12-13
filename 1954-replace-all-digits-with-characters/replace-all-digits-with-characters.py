class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        def shift(char,n):
            return chr((ord(char)-ord('a')+n) % 26 + ord('a'))
        for i in range(1,len(s),2):
            s[i] = shift(s[i-1],int(s[i]))
        return ''.join(s)
