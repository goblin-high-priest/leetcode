class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 3)

        for i in range(n):

            if lights[i] > 0:
                left = max(0, i - lights[i])
                right = min(n - 1, i + lights[i])

                diff[left] += 1
                diff[right+1] -= 1
            
        res = 0
        active = 0
        covered = -1

        for i in range(n):
            active += diff[i]

            if active == 0:
                res += 1
                active += 1
                diff[i+3] -= 1
        
        return res

