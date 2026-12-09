class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []
        start, end = newInterval

        for i in range(len(intervals)):
            currStart, currEnd = intervals[i]
            if currEnd < start:
                res.append(intervals[i])
            elif end < currStart:
                res.append([start,end])
                return res + intervals[i:]
            else:
                start = min(start, currStart)
                end = max(end, currEnd)
        
        res.append([start, end])
        return res