class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        words = sentence.split(' ')

        for i in range(len(words)):
            if words[i][0] == searchWord[0] and len(words[i]) >= len(searchWord):
                count = 1
                for j in range(1,len(searchWord)):
                    if words[i][j] == searchWord[j]:
                        count += 1
                if count == len(searchWord):
                    return i+1
        return -1