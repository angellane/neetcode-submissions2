class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:


        seen = {}
        for m in magazine:
            seen[m] = 1 + seen.get(m, 0)

        for c in ransomNote:
            if c not in seen or seen[c] == 0:
                return False
            seen[c] -= 1

        return True
            
        