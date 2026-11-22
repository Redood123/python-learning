class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        
        n = len(nums)

        left, right = 0, n

        while left < right:
            mid = (left + right) // 2

            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid

        first = left

        if first == n or nums[first] != target:
            return [-1, -1]

        left, right = 0, n

        while left < right:
            mid = (left + right) // 2

            if nums[mid] <= target:
                left = mid + 1
            else:
                right = mid

        last = left - 1

        return [first, last]
