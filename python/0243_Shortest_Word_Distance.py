class Solution:
    def shortestDistance(self, wordsDict: list[str], word1: str, word2: str) -> int:
        idx1, idx2 = -1, -1
        res = len(wordsDict) - 1

        for i in range(len(wordsDict)):

            if wordsDict[i] == word1:
                idx1 = i
            elif wordsDict[i] == word2:
                idx2 = i

            if idx1 != -1 and idx2 != -1:
                res = min(res, abs(idx1 - idx2))
        
        return res
