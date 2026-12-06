class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        a = []
        for i in s:
            if a and abs(ord(a[-1]) - ord(i)) in (1, 25):
                a.pop()
            else:
                a.append(i)
        return "".join(a)
