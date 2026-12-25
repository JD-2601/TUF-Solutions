class Solution:
    def paint(self, A: int, B: int, C: list[int]) -> int:
        low = max(C)*B
        high = sum(C)*B
        ans = high

        while low <= high :
            mid = (low + high)//2

            painters = 1
            time = 0
            
            for board in C :
                if time + board * B <= mid :
                    time += board * B 
                else :
                    painters += 1
                    time = board * B
            if painters <= A :
                ans = mid 
                high = mid - 1
            else :
                low = mid + 1
        return ans % 10000003