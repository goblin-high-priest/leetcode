class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        ROW, COL = len(land), len(land[0])
        res = []

        for i in range(ROW):
            for j in range(COL):

                if land[i][j] == 0:
                    continue
                
                if i > 0 and land[i-1][j] == 1:
                    continue
                
                if j > 0 and land[i][j-1] == 1:
                    continue
                
                r, c = i, j

                while r + 1 < ROW and land[r+1][j] == 1:
                    r += 1
                
                while c + 1 < COL and land[i][c+1] == 1:
                    c += 1

                res.append([i, j, r, c])
        
        return res
