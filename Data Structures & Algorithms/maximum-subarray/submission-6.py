class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        maxSub, curSub = nums[0], curSub = 0

        for num in nums:
            if num < 0:
                curSub = 0
            curSub += num
            maxSub = max(curSub, maxSub)
        return maxSub
        