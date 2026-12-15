class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        nums.sort()
        for i in range(len(nums)):
            if nums[i] - nums[i - 1] != 1:
                #perform some calulation and then return the number
                return (nums[i] - 1) #which would be the answer
            

        
