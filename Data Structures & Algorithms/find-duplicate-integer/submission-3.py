class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        seen = set()
        res = 0
        for num in nums:
            if num in seen:
                res += 1
            seen.add(num)


        return res
        