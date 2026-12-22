
class Solution:
    def getFloorAndCeil(self, nums, x):
        low = 0
        high = len(nums) - 1

        floor = -1
        ceil = -1

        # Floor
        while low <= high:
            mid = (low + high) // 2

            if nums[mid] <= x:
                floor = nums[mid]
                low = mid + 1
            else:
                high = mid - 1

        # Ceil
        low = 0
        high = len(nums) - 1

        while low <= high:
            mid = (low + high) // 2

            if nums[mid] >= x:
                ceil = nums[mid]
                high = mid - 1
            else:
                low = mid + 1

        return [floor, ceil]
