class Solution:
	def isCycle(self, adj: list) -> bool:
		# Code here
		n = len(adj)
		m = len(adj[0])
		visited = [0]*n
		
		def bfs(node):
		    graphq = [(node,-1)]
		    visited[node] =1
		    while graphq:
		        curr,parent = graphq.pop(0)
		        for ele in adj[curr] :
		            if not visited[ele]:
		                visited[ele] =1
		                graphq.append((ele,curr))
		            elif parent != ele:
		                return True
		    return False
		  
	    for i in range(n):
	        if not visited[i]:
	            if bfs(i):
	                return True
        return False
		  
		        
		        
		        
