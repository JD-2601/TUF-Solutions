class Solution:
    def roseGarden(self, n, nums, k, m):
        if m * k > n :
            return -1
        
        low = min(nums)
        high = max(nums)
        ans = high

        while low <= high :
            mid = (low + high)//2
            count = 0
            bouquet = 0
            
            for num in nums :
                if num <= mid :
                    count += 1
                    if count == k :
                        bouquet += 1
                        count = 0
                else :
                    count = 0
            if bouquet >= m :
                ans = mid
                high = mid - 1
            else :
                low = mid + 1
        return ans