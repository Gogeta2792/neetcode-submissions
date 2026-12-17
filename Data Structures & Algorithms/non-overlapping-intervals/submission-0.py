class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda i:i[0])

        res = []

        for start, end in intervals:
            if not res or start >= res[-1][1]:
                res.append([start, end])
            else:
                res[-1][1] = min(res[-1][1], end)
        
        return len(intervals) - len(res)