class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n, m = len(nums1), len(nums2)
        res = []
        count = {}

        if n > m:
            nums1, nums2 = nums2, nums1

        for num in nums1:
            
            if num not in count:
                count[num] = 1
            else:
                count[num] += 1
        
        for num in nums2:

            if num in count and count[num] > 0:
                res.append(num)
                count[num] -= 1
        
        return res
