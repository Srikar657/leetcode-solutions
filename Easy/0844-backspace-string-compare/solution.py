class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        def dev(s):
            r1=[]
            for i in s:
                if i != "#":
                    r1.append(i)
                else:
                    if len(r1)>=1:
                        r1.pop()
            return "".join(r1)
        return True if dev(s) == dev(t) else False
