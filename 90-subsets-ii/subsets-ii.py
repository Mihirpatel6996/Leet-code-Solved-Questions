class Solution:

    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        nums.sort()
        
        def fun(index, path):
            if index == n:
                return [path.copy()]
    
            path.append(nums[index])
            take = fun(index+1,path)
            path.pop()

            next_index = index+1

            while next_index < n and nums[next_index] == nums[index]:
                next_index +=1
            
            not_take = fun(next_index, path)
            return take+not_take
    
        return fun(0,[])
        