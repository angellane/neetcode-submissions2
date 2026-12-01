class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sortedWords = []
        for word in strs:
            sortedWords.append(''.join(sorted(word)))

        mapping = defaultdict(list)

        for i in range(len(strs)):
            
            mapping[sortedWords[i]].append(strs[i])

        return list(mapping.values())

        