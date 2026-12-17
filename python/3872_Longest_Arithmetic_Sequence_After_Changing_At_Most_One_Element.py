class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n
        
        left, right = [2] * n, [2] * n
        left[0], right[-1] = 1, 1

        for i in range(2, n):

            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1
            
        for i in range(n - 3, -1, -1):

            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1
        
        res = min(n, max(left) + 1)

        for i in range(1, n - 1):
            gap = nums[i+1] - nums[i-1]

            if gap % 2 != 0:
                continue
            
            d = gap // 2

            l, r = 1, 1

            if i >= 2 and nums[i-1] - nums[i-2] == d:
                l = left[i-1]
            
            if i + 2 < n and nums[i+2] - nums[i+1] == d:
                r = right[i+1]
            
            res = max(res, l + 1 + r)

        return res
        
