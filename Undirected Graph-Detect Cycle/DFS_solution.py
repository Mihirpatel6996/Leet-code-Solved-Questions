class Solution:
	def isCycle(self, adj: list) -> bool:
		# Code here
		n = len(adj)
		m = len(adj[0])
		visited = [0]*n
		
		def dfs(node,parent):
		    visited[node] =1
		    for ele in adj[node] :
		        if not visited[ele]:
		            visited[ele] =1
		            if (dfs(ele,node)):
		                return True
		        elif parent != ele:
		                return True
		    return False
		  
	    for i in range(n):
	        if not visited[i]:
	            if dfs(i,-1):
	                return True
        return False
