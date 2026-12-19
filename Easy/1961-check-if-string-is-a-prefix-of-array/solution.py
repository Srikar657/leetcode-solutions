class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        r=""
        for i in words:
            r+=i
            if r==s:
                return True
            elif len(r)>len(s):
                return False
        return False
