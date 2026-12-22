class Solution:
    def searchRange(self, nums, target):
        start = -1
        end = -1

        low = 0
        high = len(nums) - 1

        while low <= high :
        
            if nums[low] == target :
                start = low
                break
            else :
                low += 1
        low = 0
        high = len(nums) - 1

        # Last occurrence
        while low <= high:
            if nums[high] == target :
                end = high
                break
            else :
                high -= 1
        return [start, end]
        