class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:

        need = Counter(ransomNote)
        have = Counter(magazine)

        for c in need:
            if have[c] < need[c]:
                return False
        return True
        

        #Counter function is literally just a hashmap mapping the count of the characters to their count

        #way easier than 

        # hashmap = {}
        # for thing in list:
        #     hashmap[thing] = 1 + hashmap.get(thing, 0)

        # instead:
        # hashmap = Counter(list)

        