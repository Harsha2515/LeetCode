class Solution:
    def reverseByType(self, s: str) -> str:
        s_char = []
        alpha = []

        for i in s:
            if i<='z' and i>='a':
                alpha.append(i)
            else:
                s_char.append(i)
        
        rev_s_char = s_char[::-1]
        rev_alpha = alpha[::-1]

        result = ''
        t = 0
        p = 0

        for i in range(len(s)):
            if s[i]<='z' and s[i]>='a':
                result += rev_alpha[t]
                t+=1
            else:
                result += rev_s_char[p]
                p+=1
        return result