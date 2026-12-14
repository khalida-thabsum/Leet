
class Solution(object):
    def divide(self, dividend, divisor):
        sign = -1 if (dividend < 0) != (divisor < 0) else 1

        a = abs(dividend)
        b = abs(divisor)

        result = 0

        while a >= b:
            temp = b
            count = 1

            while a >= (temp << 1):
                temp = temp << 1
                count = count << 1

            a -= temp
            result += count

        if sign == -1:
            result = -result

        if result > 2**31 - 1:
            return 2**31 - 1

        if result < -(2**31):
            return -(2**31)

        return result
