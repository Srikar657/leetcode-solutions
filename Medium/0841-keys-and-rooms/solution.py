class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        n=len(rooms)
        g={}
        for i in range(n):
            g[i] = rooms[i]
        q=[0]
        v=set(q)
        while q:
            data=q.pop(0)
            for i in g[data]:
                if i not in v:
                    q.append(i)
                    v.add(i)
        return len(v)==n
