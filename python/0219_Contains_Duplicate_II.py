class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        window = set()

        if k == 0:
            return False

        for i in range(len(nums)):

            if nums[i] in window:
                return True
            
            if i - k >= 0:
                window.remove(nums[i-k])
            
            window.add(nums[i])
            
        return False
