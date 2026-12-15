class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False

        cards = Counter(hand)

        minheap = list(cards.keys())
        heapq.heapify(minheap)

        while minheap:
            minval = minheap[0]

            for i in range(minval, minval + groupSize):
                if i not in cards:
                    return False
                else:
                    cards[i] -= 1
                    if cards[i] == 0:
                        if i != minheap[0]:
                            return False
                        else:
                            heapq.heappop(minheap)
        
        return True