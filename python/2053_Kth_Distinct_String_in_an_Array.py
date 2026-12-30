class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter()

        for s in arr:
            count[s] += 1
        
        for s in arr:
            
            if count[s] == 1:
                k -= 1
            
            if k == 0:
                return s
        
        return ""
