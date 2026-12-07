class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        res = 0
        last_bucket = -2

        for i in range(n):

            if hamsters[i] != "H":
                continue
            
            if last_bucket == i - 1:
                continue
            
            if i + 1 < n and hamsters[i+1] == ".":
                last_bucket = i + 1
                res += 1
            elif i > 0 and hamsters[i-1] == ".":
                last_bucket = i - 1
                res += 1
            else:
                return -1
        
        return res
