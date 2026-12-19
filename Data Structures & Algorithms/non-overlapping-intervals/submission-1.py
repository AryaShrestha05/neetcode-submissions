
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda interval: interval[1])
        removed = 0
        lastEnd = float('-inf')
        for start, end in intervals:
            if start < lastEnd:
                removed += 1
            else:
                lastEnd = end
        return removed
