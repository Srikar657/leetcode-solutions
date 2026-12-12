class Solution(object):
    def checkZeroOnes(self, s):
        """
        :type s: str
        :rtype: bool
        """
        c1,c2=0,0
        maxs1,maxs2=0,0
        for i in s:
            if i =='1':
                c1+=1
                c2=0
                maxs1=max(maxs1,c1)
            else:
                c2+=1
                c1=0
                maxs2=max(maxs2,c2)
        return True if maxs1>maxs2 else False
