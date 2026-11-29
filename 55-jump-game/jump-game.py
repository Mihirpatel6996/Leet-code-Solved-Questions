class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_jump = 0
        for i in range(0,len(nums)):
            if i > max_jump:
                return False
            
            max_jump = max(max_jump, nums[i] +i)
        
        return True
        