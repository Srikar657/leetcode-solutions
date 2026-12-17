class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        graph={}
        for u1,v1 in edges:
            graph[u1]=graph.get(u1,0)+1
            graph[v1]=graph.get(v1,0)+1
            if graph[u1]==len(edges):
                return u1
            elif graph[v1]==len(edges):
                return v1
