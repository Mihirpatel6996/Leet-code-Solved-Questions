class Solution:
    @staticmethod
    def fun(index,s,path,res):
        if index == len(s):
            res.append(path.copy())
            return
        
        for i in range(index, len(s)):
            if Solution.isPalindrome(s,index,i):
                path.append(s[index: i+1])
                Solution.fun(i+1,s,path,res)
                path.pop()
    
    @staticmethod
    def isPalindrome(s,start,end):
        while(start<=end):
            if s[start] != s[end]:
                return False
            
            start+=1
            end-=1
        return True
    def partition(self, s: str) -> list[list[str]]:
        res = []
        path=[]
        Solution.fun(0,s,path,res)
        return res
        