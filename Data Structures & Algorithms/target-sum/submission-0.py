class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

        #I want to be able to start with a number and for that number explore the rest of the possibilites to see what would add up to the target, if it isnt possible then we dont search that far, we could use something like a hashmap to easily check if there is a possible combo in our array already 


        def backtrack(i, total):
            if i == len(nums):
                return total == target

            return (backtrack(i + 1, total + nums[i]) + backtrack(i + 1, total - nums[i]))

        return backtrack(0, 0)
        