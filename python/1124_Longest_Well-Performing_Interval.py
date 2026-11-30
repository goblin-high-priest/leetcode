class Solution:
    def longestWPI(self, hours: list[int]) -> int:
        score = 0
        res = 0

        first = {0: -1}

        for i, hour in enumerate(hours):

            if hour > 8:
                score += 1
            else:
                score -= 1
            
            if score > 0:
                res = i + 1
            
            elif score - 1 in first:
                res = max(res, i - first[score-1])
            
            if score not in first:
                first[score] = i
            
        return res
