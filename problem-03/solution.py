class Solution:
    def expand(self,s,left,right):
        while(left >= 0 and right < len(s) and s[left] ==s[right]):
            left -= 1
            right += 1
        return left + 1,right - 1

    def longestPalindrome(self, s: str) -> str:
        start = 0
        max_len = 0

        for i in range(len(s)):
            left1, right1 = self.expand(s, i, i)

            left2, right2 = self.expand(s, i, i+1)

            len1 = right1 - left1 + 1
            len2 = right2 - left2 + 1

            if len1 > max_len:
                start = left1
                max_len = len1

            if len2 > max_len:
                start = left2
                max_len = len2

        return s[start:start + max_len]