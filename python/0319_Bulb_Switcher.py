class Solution:
    def bulbSwitch(self, n: int) -> int:
        left, right = 0, n

        while left <= right:
            mid = (left + right) // 2

            if mid * mid <= n:
                left = mid + 1
            else:
                right = mid - 1
            
        return right
