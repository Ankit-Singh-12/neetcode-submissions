class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        ans = 0
        prev_end = -math.inf

        for start, end in intervals:
            if start < prev_end:
                ans += 1
                prev_end = min(prev_end, end)
            else:
                prev_end = end
        
        return ans