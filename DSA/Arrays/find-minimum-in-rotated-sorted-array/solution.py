class Solution:
    def findMin(self, arr):
        low = 0
        high = len(arr) - 1
        ans = float('inf')

        while low <= high :
            mid = (low + high)//2
            # left hald is sorted
            if arr[low] <= arr[mid] :
                ans = min(ans,arr[low])
                low = mid + 1
            # right half is sorted
            else :
                ans = min(ans, arr[mid]) 
                high = mid - 1
        return ans