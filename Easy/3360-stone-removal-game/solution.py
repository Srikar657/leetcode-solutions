class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        res=False
        s=10
        while n>=0 and n >=s:
            n-=s
            s-=1
            res=True
            if n >=s:
                res=False
                n-=s
                s-=1
        return res
