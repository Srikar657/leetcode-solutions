class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        n=len(isConnected)
        visited=[0]*n
        count=0
        for i in range(n):
            if visited[i]==0:
                count+=1
                visited[i]=1
                q=[]
                q.append(i)
                while(len(q)>0):
                    a=q.pop(0)
                    for j in range(n):
                        if(isConnected[a][j]==1 and visited[j]==0):
                            q.append(j)
                            visited[j]=1
        return count
