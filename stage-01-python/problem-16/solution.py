class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        if dividend == -2**31 and divisor == -1:
            return 2**31 - 1

        negetive = (dividend < 0) != (divisor < 0) 

        a = abs(dividend)
        b = abs(divisor)
        result = 0

        while a >= b:
            shift = 0
            while a >= b << (shift + 1):
                shift += 1
            
            a -= b << shift
            result += 1 << shift

        if negetive:
            result = -result
        
        return result