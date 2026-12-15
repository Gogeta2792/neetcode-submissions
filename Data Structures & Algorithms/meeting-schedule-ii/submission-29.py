"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key = lambda i:i.start)

        minheap = []

        for interval in intervals:
            start, end = interval.start, interval.end
            if minheap and start >= minheap[0]:
                heapq.heappop(minheap)
            heapq.heappush(minheap, end)
        
        return len(minheap)