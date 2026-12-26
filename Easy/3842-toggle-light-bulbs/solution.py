class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        s = [0] * 101
        for i in bulbs:
            s[i] += 1
        r = []
        for i in range(len(s)):
            if s[i] % 2 != 0:
                r.append(i)
        return r
