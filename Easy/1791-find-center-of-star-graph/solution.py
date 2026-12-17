class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        v=len(edges)+1
        graph={i : 0 for i in range(v+1)}
        for u1,v1 in edges:
            graph[u1]+=1
            graph[v1]+=1
        maxs=graph[1]
        print(graph)
        for i in range(1,len(graph)):
            if graph[i]>=maxs:
                maxs=graph[i]
                t=i
        return t
