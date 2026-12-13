#递归 重看

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        
        phone = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        result = []

        if not digits:
            return result

        def backtrack(index, path):

            if index == len(digits):
                result.append(path)
                return

            letters = phone[digits[index]]

            for letter in letters:

                backtrack(index + 1, path + letter)

        backtrack(0, "")

        return result
