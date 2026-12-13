
class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        n = len(s)
        i = 0
        j = k
        count = 0

        # Count vowels in the first window
        for t in s[:k]:
            if t in 'aeiou':
                count += 1

        maxCount = count

        while j < n:

            # Remove outgoing character
            if s[i] in 'aeiou':
                count -= 1

            # Add incoming character
            if s[j] in 'aeiou':
                count += 1

            maxCount = max(maxCount, count)

            i += 1
            j += 1

        return maxCount
