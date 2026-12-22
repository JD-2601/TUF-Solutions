class Solution:
    def upperBound(self, nums, x):
        low = 0
        high = len(nums)
        ans = len(nums)

        while low < high :
            mid = (low + high)//2
            if x < nums[mid] :
                ans = mid
                high = mid 
            else :
                low = mid + 1

        return ans
            
        