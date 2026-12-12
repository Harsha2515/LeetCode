from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        ordi = defaultdict(list)

        for i in strs:
            key = ''.join(sorted(i))
            ordi[key].append(i)

        return list(ordi.values())