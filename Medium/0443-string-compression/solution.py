class Solution(object):
    def compress(self, chars):
        """
        :type chars: List[str]
        :rtype: int
        """
        n=len(chars)
        res=[]
        i=0
        j=0
        while i<len(chars):
            c=1
            j=i+1
            while j<(len(chars)) and chars[i]==chars[j]:
                    c+=1
                    j+=1
            res.append(str(chars[i]))
            if c >1:
                res.extend(list(str(c)))
            i=j
        chars[:]=res
