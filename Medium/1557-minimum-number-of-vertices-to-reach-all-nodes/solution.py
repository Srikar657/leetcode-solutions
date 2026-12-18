class Solution(object):
    def findSmallestSetOfVertices(self, n, edges):
        """
        :type n: int
        :type edges: List[List[int]]
        :rtype: List[int]
        """
        graph={ i : 0 for i in range(n)}
        for u,v in edges:
            graph[v]+=1
        l=[]
        for i in graph:
            if graph[i]==0:
                l.append(i)
        return l
