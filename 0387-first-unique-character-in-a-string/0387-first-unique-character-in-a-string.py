class Solution(object):
    def firstUniqChar(self, s):
        for i in range(0,len(s)):
            count=s[i]
            if s.find(count)==s.rfind(count):
                return i
        return -1
        