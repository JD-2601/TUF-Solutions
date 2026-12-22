class Solution:
    def minimumRateToEatBananas(self, nums, h):
       
       low = 1
       high = max(nums)
       ans = high

       while low <= high :
        mid = (low + high)//2
        total = 0

        for num in nums :
            total += (num + mid - 1)//mid
        if total <= h :
            ans = mid
            high = mid - 1
        else :
            low = mid + 1
       return ans