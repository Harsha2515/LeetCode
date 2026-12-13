class Solution:
    def arrangeWords(self, text: str) -> str:
        textlist = text.split(' ')
        textlist[0] = textlist[0].lower()

        textlist = sorted(textlist,key = len)
        textlist[0] = textlist[0].capitalize()
        return ' '.join(textlist)