class Solution:
    def search(self, nums: List[int], target: int) -> int:

        #already sorted = binary search

        l, r = 0, len(nums) - 1

        while l <= r:
            m = (r +l) // 2 #middle value, do we have to consider whether it is odd or even?
            if nums[m] < target:
                l = m + 1
            elif nums[m] > target:
                r = m - 1
            else:
                return m

        return -1
                

            
        