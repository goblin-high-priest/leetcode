class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)

        if m == 0:
            return True
        
        if m > len(t):
            return False
        
        zero = 0
        one = 0

        for c in t:

            if one < m and s[one] == c:
                one += 1
            
            one = max(one, zero + 1)

            if zero < m and s[zero] == c:
                zero += 1
            
            if one >= m:
                return True
            
        return False
