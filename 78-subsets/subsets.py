class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n = len(nums)
        
        def fun(index, path):
            if index == n:
                return [path.copy()]
    
            path.append(nums[index])
            take = fun(index+1,path)
            path.pop()
            not_take = fun(index+1, path)

            return take+not_take
    
        return fun(0,[])

  


  
  

  
      




        
        