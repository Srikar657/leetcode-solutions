class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        queue={i : [] for i in range(n)}
        for u1,v1 in edges:
            queue[u1].append(v1)
            queue[v1].append(u1)
        def bfs(s,dest):
            q=[]
            v=set()
            q.append(s)
            v.add(s)
            while q:
                data=q.pop(0)
                if data == dest:
                    return True
                for i in queue[data]:
                    if i not in v:
                        q.append(i)
                        v.add(i)
        if bfs(source,destination) == True:
            return True
        else:
            return False
