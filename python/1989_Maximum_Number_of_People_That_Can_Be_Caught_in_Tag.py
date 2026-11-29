class Solution:
    def catchMaximumAmountofPeople(self, team: list[int], dist: int) -> int:
        n = len(team)
        i, j = 0, 0
        res = 0

        while i < n and j < n:

            while i < n and team[i] != 1:
                i += 1
            
            while j < n and team[j] != 0:
                j += 1
            
            if i == n or j == n:
                break
            
            if abs(i - j) <= dist:
                res += 1
                i += 1
                j += 1
            elif i < j:
                i += 1
            else:
                j += 1
        
        return res
