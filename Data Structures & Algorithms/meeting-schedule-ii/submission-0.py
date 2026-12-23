"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted(interval.start for interval in intervals)
        ends = sorted(interval.end for interval in intervals)

        startIndex = endIndex = 0
        active = 0
        maximum = 0

        while startIndex < len(starts):
            if starts[startIndex] < ends[endIndex]:
                active += 1
                maximum = max(maximum,active)
                startIndex += 1
            else:
                active-= 1
                endIndex += 1
            
        return maximum