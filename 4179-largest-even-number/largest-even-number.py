class Solution:
    def largestEven(self, s: str) -> str:
        n = len(s) - 1
        num = list(s)

        while n>=0:
            if num[n] == '2':
                break
            else:
                n -= 1
        
        result = ''.join(num[0:n+1])
        return result
        