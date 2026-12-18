class Solution(object):
    def destCity(self, paths):
        """
        :type paths: List[List[str]]
        :rtype: str
        """
        degree={}
        for i,j in paths:
            degree[i]=[0,0]
            degree[j]=[0,0]
        for u,v in paths:
            degree[v][0]+=1
            degree[u][1]+=1
        for i in degree:
            if degree[i][1]==0:
                return i
        return -1
