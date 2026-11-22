class Solution:
    def myAtoi(self, s: str) -> int:
        
        i = 0
        n = len(s)

        while i < n and s[i] == ' ':
            i += 1

        sign = 1
        if i < n and s[i] == '+':
            sign = 1
            i += 1
        elif i < n and s[i] == '-':
            sign = -1
            i += 1

        limit = 2**31 - 1 if sign == 1 else 2**31

        result = 0
        while i < n and '0' <= s[i] <= '9':
            digit = int(s[i])

            if result > limit // 10 or (result == limit // 10 and digit > limit % 10):
                return sign * limit

            
            result = result * 10 + digit
            i += 1

        return sign * result