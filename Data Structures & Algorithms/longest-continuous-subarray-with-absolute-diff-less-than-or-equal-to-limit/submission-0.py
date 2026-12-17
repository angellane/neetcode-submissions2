class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:
        res = 0
        for i in range(len(nums)):
            
            for j in range(i, len(nums)):
                sub = nums[i : j + 1]
                if max(sub) - min(sub) <= limit:
                    res = max(res, j - i + 1)

        return res
        