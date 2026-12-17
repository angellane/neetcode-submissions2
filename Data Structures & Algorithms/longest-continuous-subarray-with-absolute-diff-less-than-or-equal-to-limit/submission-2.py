class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        l, r = 0, 1
        #maintain a window using l and r 
        # track max and min inside the window 
        # if max - min > limit shrink from left
        # otherwise update longest length r - l + 1
        res = 0
        while r < len(nums):
            sub = nums[l : r + 1]
            while max(sub) - min(sub) > limit:
                l += 1
                sub = nums[l : r + 1]
            res = max(res, r - l + 1)
            r += 1


        return res


