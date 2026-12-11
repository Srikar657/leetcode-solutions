class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        res=[]
        for i in tokens:
            if i == "+":
                res.append(res.pop(-2)+res.pop(-1))
            elif i == "-":
                b = res.pop()
                a = res.pop()
                res.append(a-b)
            elif i == "*":
                res.append(res.pop(-2)*res.pop(-1))
            elif i == "/":
                b = res.pop()
                a = res.pop()
                n=(int(a//b))
                if n<0 and a%b!=0:
                    n+=1
                res.append(n)
            else:
                res.append(int(i))
        return res[-1]
