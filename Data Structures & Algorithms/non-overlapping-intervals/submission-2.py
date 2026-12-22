class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda i:i[0])

        start_len = len(intervals)
        end_len = 0
        curr_end = float("-INF")

        for start, end in intervals:
            if curr_end <= start:
                end_len += 1
                curr_end = end
            else:
                curr_end = min(curr_end, end)
        
        return start_len - end_len