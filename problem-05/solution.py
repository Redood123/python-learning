class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1

        x=abs(x)
        MAX = (2**31 - 1) / 10
        MAX_GE = (2**31 - 1) % 10
        MIN_GE = -(2**31) % 10
        result = 0

        while x:
            digit = x % 10
            x = x // 10

            if result > MAX or (result == MAX and digit > (MAX_GE if sign == 1 else MIN_GE)):
                return 0

            result = result*10 + digit 

        return sign*result