class Solution:
    def passwordStrength(self, password: str) -> int:
        uniq = set(list(password))
        strength = 0
        for i in uniq:
            if i<='z' and i>='a':
                strength += 1
            elif i<='Z' and i>='A':
                strength += 2
            elif i<='9' and i>='0':
                strength += 3
            elif i in '!@#$':
                strength += 5
        
        return strength

