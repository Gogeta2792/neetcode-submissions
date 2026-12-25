class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        
        count = Counter(hand)
        minheap = list(count.keys())
        heapq.heapify(minheap)

        while minheap:
            minval = minheap[0]
            for card in range(minval, minval + groupSize):
                if card not in count:
                    return False
                
                count[card] -= 1
                if count[card] == 0:
                    if card != minheap[0]:
                        return False
                    else:
                        heapq.heappop(minheap)
        
        return True