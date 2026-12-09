class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)

        maxheap = []
        for c in cnt.values():
            heapq.heappush_max(maxheap, c)
        
        q = deque()
        time = 0

        while maxheap or q:
            time += 1
            if maxheap:
                val = heapq.heappop_max(maxheap) - 1
                if val:
                    q.append([val, time + n])
            
            if q and q[0][1] == time:
                heapq.heappush_max(maxheap, q.popleft()[0])
        
        return time