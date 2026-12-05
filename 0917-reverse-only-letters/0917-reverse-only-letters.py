class Solution(object):
    def reverseOnlyLetters(self, s):
        s=list(s)
        l=len(s)-1
        i=0
        while i<l:
            if not s[i].isalpha():
                i+=1
            elif not s[l].isalpha():
                l-=1
            else:
                s[i],s[l]=s[l],s[i]
                i+=1
                l-=1
        return "".join(s)