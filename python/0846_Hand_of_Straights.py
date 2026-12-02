class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        n = len(hand)

        if n % groupSize != 0:
            return False
        
        count = Counter(hand)
        
        for start in sorted(count):

            if count[start] == 0:
                continue
            
            need = count[start]

            for num in range(start, start + groupSize):

                if count[num] < need:
                    return False
                
                count[num] -= need
            
        return True
