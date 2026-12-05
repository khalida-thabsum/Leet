class Solution(object):
    def reverseBits(self, n):
        binary = bin(n)[2:].zfill(32)
        rev = binary[::-1]
        return int(rev,2)
        
        