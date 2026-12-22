class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = {}
        res = 0

        for c in s:

            if c not in count:
                count[c] = 1
            else:
                count[c] += 1
            
        if len(count) <= k:
            return 0
        
        freq = sorted(count.values())

        remove = len(count) - k

        for i in range(remove):
            res += freq[i]
        
        return res
