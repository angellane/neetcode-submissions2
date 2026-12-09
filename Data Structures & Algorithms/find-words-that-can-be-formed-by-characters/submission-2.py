class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        #probably want to map letter to frequency in chars
        #Then see if for a word in words if every character is in that word, then decrement the count accordingly remove the letters from the lsit 
        #could we do this by representing our hashmap as a list? 
        charCount = {}
        res = 0
        for i in range(len(chars)):
            charCount[chars[i]] = 1 + charCount.get(chars[i], 0)
        goodString = 0
        for word in words:
            tempCount = charCount.copy()
            curr = 0
            for j in range(len(word)):
                if word[j] in tempCount and tempCount[word[j]] > 0:
                    curr += 1
                    tempCount[word[j]] -= 1 
            if curr == len(word):
                res += curr

        return res



        