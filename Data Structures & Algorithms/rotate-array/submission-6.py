class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """

        k = k % len(nums) #this ensures we dont over rotated for no reason, there is no point in doing 100 rotations when it would be the same thing as not rotating at all

        def reversal(l, r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l+=1
                r-=1
        
        nums.reverse()
        reversal(0, k - 1)
        reversal(k, len(nums) - 1)
        return nums
        