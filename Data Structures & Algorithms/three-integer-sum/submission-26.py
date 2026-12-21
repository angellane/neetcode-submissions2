class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        for i in range(len(nums)):
            l, r = i + 1, len(nums) - 1
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            while l < r:
                triplet = nums[i] + nums[l] + nums[r]
                if triplet < 0:
                    l += 1
                elif triplet > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]: #we only want to skip duplicate L values after finding a valid triplet
                        l += 1
                    
                
            
        
        return res

        
                    
                    
                
        