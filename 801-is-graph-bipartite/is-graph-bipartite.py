class Solution:
    def isBipartite(self, graph: list[list[int]]) -> bool:
        n = len(graph)
        color = [-1] * n

        for start in range(n):
            if color[start] != -1:
                continue
            
            graphq = []
            graphq.append(start)
            color[start] =0

            while graphq:
                node = graphq.pop(0)

                for i in graph[node]:
                    
                    # if adjacent node is not yet colored 
                    # we will give the opposite color of the node 

                    if color[i] == -1 :
                        color[i] = 1- color[node]
                        graphq.append(i)

                    # if the adjacent node having the same color then someone did color it on a different path 

                    elif color[i] == color[node] :
                        return False

        return True 
        
        