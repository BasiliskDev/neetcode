"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

from functools import cmp_to_key

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        def comp(a, b):
            return a.start - b.start
        intervals = sorted(intervals, key=cmp_to_key(comp))
        print([interval.start for interval in intervals])
        for i in range(1, len(intervals)):
            prevEnd = intervals[i-1].end
            currStart = intervals[i].start
            if (currStart < prevEnd):
                return False
        return True
        
