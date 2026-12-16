class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minheap = []

        for point in points:
            x, y = point
            distance = x ** 2 + y ** 2
            heapq.heappush(minheap, [distance, point])

        res = []

        for i in range(k):
            res.append(heapq.heappop(minheap)[1])
        
        return res