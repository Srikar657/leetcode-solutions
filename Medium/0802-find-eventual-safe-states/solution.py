class Solution(object):
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
        n=len(graph)
        d={i:0 for i in range(n)}
        gr={i:[] for i in range(n)}
        for i in range(n):
            k=graph[i]
            for j in range(len(k)):
                gr[k[j]].append(i)
                d[i]+=1
        q=[]
        ans=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        while q:
            data=q.pop(0)
            for i in gr[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        for i in d:
            if d[i]==0:
                ans.append(i)
        return ans
