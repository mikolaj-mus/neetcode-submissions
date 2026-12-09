"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted(i.start for i in intervals) 
        ends = sorted(i.end for i in intervals) 
        s, e = 0, 0
        counter = 0
        max_c = 0

        while s < len(intervals):
            if starts[s] < ends[e]:
                s += 1
                counter += 1
            else:
                e += 1
                counter -= 1
            max_c = max(counter, max_c)

        return max_c
