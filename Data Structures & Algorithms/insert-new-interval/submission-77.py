class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        res = []

        start, end = newInterval

        for i in range(len(intervals)):
            curr_start, curr_end = intervals[i]

            if end < curr_start:
                res.append([start, end])
                return res + intervals[i:]
            elif curr_end < start:
                res.append(intervals[i])
            else:
                start = min(curr_start, start) 
                end = max(curr_end, end)
        
        res.append([start, end])

        return res