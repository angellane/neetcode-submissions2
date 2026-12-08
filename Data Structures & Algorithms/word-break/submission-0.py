class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        DictWord = '' #some way of sorting every element in the hashmap
        # then joining them as a single string
        #then it should be compared to the string that we are given, or maybe if the string we are given id included within that sorted dictionary string ten we could return true?

        for word in wordDict:
            DictWord += word
        

        if s in DictWord:
            return True
        return False
             
        