class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        
        visited_array = [0]*len(isConnected)
        count = 0

        for start in range (len(isConnected)):
            if visited_array[start]:
                continue
            
            count +=1
            temp_q = [start]
            visited_array[start] =1
            
        
            while temp_q:
                node = temp_q.pop(0)                
                for index,connected in enumerate(isConnected[node]):
                    if connected and not visited_array[index]:
                        visited_array[index] =1
                        temp_q.append(index)
        
        return count
        