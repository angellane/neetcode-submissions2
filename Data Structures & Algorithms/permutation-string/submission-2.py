class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
            #make counter of s1 seeing what we need and then set pointers on l2 and check if the character in s2 is in what we need, then we can decrement what we need, maybe making a copy of it for that iteration. 
        need = {}
        for i in range(len(s1)):
            need[s1[i]] = 1 + need.get(s1[i], 0)

        l, r = 0, 0 
        tempNeed = need.copy()
        
        while r < len(s2):
            if s2[r] in tempNeed and tempNeed[s2[r]] > 0:
                tempNeed[s2[r]] -= 1
                r += 1
                if r - l == len(s1):
                    return True
            
            else:
                if l < r:
                    if s2[l] in tempNeed:
                        tempNeed[s2[l]] += 1
                        l += 1
                else:
                    l += 1
                    r += 1
            
                
        return False
        