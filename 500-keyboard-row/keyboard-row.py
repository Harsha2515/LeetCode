class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        result = []
        for word in words:
            count1 = 0
            count2 = 0
            count3 = 0
            for i in word.lower():
                if i in 'asdfghjkl':
                    count2 += 1
                elif i in 'qwertyuiop':
                    count1 += 1
                else:
                    count3 += 1
            
            if len(word) == count1 or len(word) == count2 or len(word) == count3:
                result.append(word)
        return result