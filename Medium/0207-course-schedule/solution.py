class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        d={i:0 for i in range(numCourses)}
        graph={i:[] for i in range(numCourses)}
        for u in prerequisites:
            d[u[1]]+=1
            graph[u[0]].append(u[1])
        q=[]
        ans=[]
        for i in d:
            if d[i]==0:
                q.append(i)
        if len(q)<=0:
            return False
        while q:
            data=q.pop(0)
            ans.append(data)
            for i in graph[data]:
                d[i]-=1
                if d[i]==0:
                    q.append(i)
        return len(ans)==numCourses
        
