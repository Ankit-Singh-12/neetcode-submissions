class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        kept = 0
        prev_end = -math.inf

        for start, end in intervals:
            if start >= prev_end:
                kept += 1
                prev_end = end
        
        return len(intervals) - kept