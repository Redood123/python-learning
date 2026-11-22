class Solution:
    def generateParenthesis(self, n: int) -> list[str]:

        result = []
        def back(path, left, right):
            if left == n and right == n:
                result.append(path)
                return
            if left < n:
                back(path + '(', left + 1, right)
            if right < left:
                back(path + ')', left, right + 1)

        back("", 0, 0)
        return result