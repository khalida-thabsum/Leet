class Solution(object):
    def removeStars(self, s):
        l=[]
        for ch in s:
            if ch=='*':
                l.pop()
            else:
                l.append(ch)
        return "".join(l)

        