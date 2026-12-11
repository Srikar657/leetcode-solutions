class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = []
        for i in s:
            if i == "]":
                r = ""
                while res[-1] != '[':
                    r = res.pop()+r
                res.pop()
                n = ""
                while res and res[-1].isdigit():
                    n += res.pop()
                res.append(r * int(n[::-1]))
            else:
                res.append(i)
        r = ""
        for i in res:
            r += i
        return r
