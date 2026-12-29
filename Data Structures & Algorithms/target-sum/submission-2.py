class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        #need to look through the options in the array, explore the possibilites of adding or subtracting, if our value will become the target then we can return the subarray. Could use a hashmap for caching?


        def backtrack(i, total):
            if i == len(nums):
                return total == target

            else:
                return (backtrack(i + 1, total + nums[i]) + backtrack(i + 1, total - nums[i]))

        return backtrack(0, 0)
        