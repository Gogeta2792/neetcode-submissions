class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        cnt = Counter(tasks)

        maxheap = []

        for val in cnt.values():
            heapq.heappush_max(maxheap, val)
        
        q = deque()
        time = 0

        while q or maxheap:
            time += 1
            if maxheap:
                task = heapq.heappop_max(maxheap) - 1
                if task > 0:
                    q.append((task, time + n))
            if q and time == q[0][1]:
                task = q.popleft()[0]
                heapq.heappush_max(maxheap, task)
        
        return time