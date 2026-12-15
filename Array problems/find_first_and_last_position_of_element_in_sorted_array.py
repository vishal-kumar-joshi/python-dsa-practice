class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left = 0
        right = len(nums) - 1
        result1 = -1
        result2 = -1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                result1 = mid
                right = mid -1 
            elif nums[mid] < target :
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1

        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                result2 = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1

        return [result1, result2]
