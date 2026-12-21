class Solution(object):
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
        n=len(graph)
        d={u:0 for u in range(n)}  # 0:1
        rev={u:[] for u in range(n)}  #  1:[0]
        for u in range(n): #0
            for v in graph[u]:  #1
                d[u]+=1   #d[0]
                rev[v].append(u)
        q=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        ans=[]
        while q:
            data=q.pop(0)  #5
            ans.append(data)
            for i in rev[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        return sorted(ans)
