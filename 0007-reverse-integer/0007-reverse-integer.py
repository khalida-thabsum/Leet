class Solution(object):
    def reverse(self, x):
        rev=0
        negative = False
        if x<0:
            x=-x
            negative = True
        while x!=0:
            digit=x % 10
            if (rev == 214748364 and digit > 7) or (rev > 214748364):
                return 0
            rev=rev*10 + digit
            x//=10
        if negative ==True: rev= -rev
        return rev    