class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        r={i : 0 for i in range(10)}
        for i in s:
            if i.isdigit():
                r[int(i)]=1
        k=[]
        c=0
        for i in r:
            if r[i] == 1:
                k.append(i)
                c+=1
        if c>1:
            return k[-2]
        return -1
