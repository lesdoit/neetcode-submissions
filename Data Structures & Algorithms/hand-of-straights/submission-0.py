from collections import Counter
class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        freq = Counter(hand)

        cur = 0
        while cur < len(hand):
            curNum = hand[cur]
            
            for i in range(groupSize):
                if freq[curNum] > 0:
                    freq[curNum] -= 1
                else:
                    return False
                curNum += 1
            
            # set the next available smallest number as next curNum
            while cur < len(hand) and freq[hand[cur]] == 0:
                cur += 1
        
        return True

        

