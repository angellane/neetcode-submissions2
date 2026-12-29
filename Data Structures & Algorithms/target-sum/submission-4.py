class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        cache = {}
        #need to look through the options in the array, explore the possibilites of adding or subtracting, if our value will become the target then we can return the subarray. Could use a hashmap for caching?
        def backtrack(i, total):
            if (i, total) in cache:
                return cache[(i, total)]
            if i == len(nums):
                return 1 if total == target else 0 

            cache[(i, total)] = backtrack(i + 1, total + nums[i]) + backtrack(i + 1, total - nums[i])
            
            return cache[(i, total)]
        return backtrack(0, 0)

        #I had the right idea but because we have to explore CHOICES we can't use nested loops, we have to backtrack. Then we can store our possible combos in the map so they can be retrieved faster, rather than being recalculated