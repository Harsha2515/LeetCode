class Solution:
    from collections import Counter
    def maxFreqSum(self, s: str) -> int:
        freq = Counter(s)

        count = 0
        freqVol = Counter()
        freqCons = Counter()
        for key,val in freq.items():
            if key in ['a','e','i','o','u']:
                freqVol[key] += freq[key]
            else:
                freqCons[key] += freq[key]

        if freqVol:
            count += freqVol.most_common(1)[0][1]
        if freqCons:
            count += freqCons.most_common(1)[0][1]
        return count
