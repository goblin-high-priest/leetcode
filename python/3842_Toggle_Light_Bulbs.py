class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter()
        res = []

        for bulb in bulbs:
            count[bulb] += 1

        for i in range(1, 101):

            if i in count and count[i] % 2 == 1:
                res.append(i)
        
        return res
