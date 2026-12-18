class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        cout = 0
        for i in range(len(nums)):
            for j in range(i, len(nums)):
                if nums[i] == nums[j]:
                    cout += 1

        return cout
        