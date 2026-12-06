class Solution(object):
    def checkPerfectNumber(self, num):
        i=1
        sum=0
        if num<=1:
            return False
        while i*i<=num:
            if num%i==0:
                sum+=i
                if i != num//i and num//i != num:
                    sum+=num//i
            i+=1
        return sum==num