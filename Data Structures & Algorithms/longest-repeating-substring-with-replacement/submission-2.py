class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        count = 0
        maxFreq = 0
        res = 0

        freq = {}
        l = 0

        for r in range(len(s)):
            freq[s[r]] = 1 + freq.get(s[r], 0)
            maxFreq = max(maxFreq, freq[s[r]])

            if (len(s[l : r + 1]) - maxFreq) > k:
                freq[s[l]] -= 1
                l += 1
            res = max(res, len(s[l: r +1]))
        return res

        

