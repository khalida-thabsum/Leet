
class Solution(object):
    def buildArray(self, target, n):
        res = []
        
        j = 0
        
        for i in range(1, n + 1):
            res.append("Push")
            
            if i == target[j]:
                j += 1
            else:
                res.append("Pop")
            
            if j == len(target):
                break
                
        return res
