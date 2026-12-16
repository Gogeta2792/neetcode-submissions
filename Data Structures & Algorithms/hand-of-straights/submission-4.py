class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        
        cards_count = Counter(hand)
        minheap = list(cards_count.keys())
        heapq.heapify(minheap)

        while minheap:
            minval = minheap[0]

            for card in range(minval, minval + groupSize):
                if card not in cards_count:
                    return False

                cards_count[card] -= 1
                if cards_count[card] == 0:
                    if card != minheap[0]:
                        return False
                    heapq.heappop(minheap)
        
        return True