class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:

        need = Counter(ransomNote)
        have = Counter(magazine)

        for c in need:
            if have[c] < need[c]:
                return False
        return True
        