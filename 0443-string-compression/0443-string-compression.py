class Solution(object):
    def compress(self, chars):
        write = read= 0
        while read<len(chars):
            ch = chars[read]
            count=0
            while read< len(chars) and chars[read]==ch:
                read+=1
                count+=1
            chars[write]=ch
            write+=1
            if count>1:
                for d in str(count):
                    chars[write]=d
                    write+=1
        return write 