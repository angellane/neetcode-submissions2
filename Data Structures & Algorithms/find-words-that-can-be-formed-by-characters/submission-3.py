class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        charCount = Counter(chars)
        res = 0
        for word in words:
            tempCount = charCount.copy()
            curr = 0
            for j in range(len(word)):
                if word[j] in tempCount:
                    curr += 1
                    tempCount[word[j]] -= 1

                if curr == len(word):
                    res += curr

        return res

                
                    
        