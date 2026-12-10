class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        i,j=0,0
        r,c=0,0
        n=len(s)
        while j<n:
            if s[j] not in s[i:j]:
                c+=1
                j+=1
            else:
                while s[j] in s[i:j]:
                    i+=1
                    c-=1
            if c == 3:
                i+=1
                c-=1
                r+=1
        return r
