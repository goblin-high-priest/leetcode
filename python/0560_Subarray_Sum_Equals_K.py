class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = {0: 1}
        prefix = 0
        res = 0

        for num in nums:
            prefix += num

            if prefix - k in count:
                res += count[prefix-k]
            
            if prefix not in count:
                count[prefix] = 1
            else:
                count[prefix] += 1
            
        return res

