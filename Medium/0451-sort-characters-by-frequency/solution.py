class Solution(object):
    def frequencySort(self, s):
        """
        :type s: str
        :rtype: str
        """
        res=[0]*125
        for i in s:
            res[ord(i)]+=1
        q=max(res)
        r=[]
        while q>0:
            for i in range(len(res)):
                if res[i]==q:
                    while res[i]>0:
                        r.append(chr(i))
                        res[i]-=1
            q-=1
        return "".join(r)
        
