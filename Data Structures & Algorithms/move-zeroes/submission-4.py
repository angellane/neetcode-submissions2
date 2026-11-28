class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
#If we see a zero we want to put it in the next available position for it at the end of the list, then if we see a good number we want to move that to the next available position at the start of the list 
        l = 0
        
        for r in range(len(nums)):
            if nums[r] != 0:
                nums[l], nums[r] = nums[r], nums[l]
                l+=1
            r += 1
        return nums
        