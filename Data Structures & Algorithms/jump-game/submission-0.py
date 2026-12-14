class Solution:
    def canJump(self, nums: List[int]) -> bool:
        #moving through the list we see what the value of the first element is and then we move forward to that element 

        #would we need to see what the difference between the last and current element is and if the next element has that value then we know we can return true?

        def dfs(i):
            #we probably want to save the index that we are currently on
            if i == len(nums) - 1:
                return True

            for jump in range(1, nums[i] + 1):
                next_index = i + jump
                if dfs(next_index):
                    return True
            
            return False

            
            

        for i in range(len(nums)):
            if not dfs(0):
                return False
        return True
        