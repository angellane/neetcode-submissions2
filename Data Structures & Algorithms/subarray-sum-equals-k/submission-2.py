class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        # we want to track how many subarrays add up to k 
        #hashmap mapping the number to the index or something?
        res = 0
        for i in range(len(nums)):
            sum = 0
            for j in range(i, len(nums)):
                sum += nums[j]
                if sum == k:
                    res += 1


        return res
        
        


        