class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals)
        prevEnd = intervals[0][1]
        ret = 0
        for i in range(1, len(intervals)):
            if (intervals[i][0] >= prevEnd):
                prevEnd = intervals[i][1]
            else:
                prevEnd = min(prevEnd, intervals[i][1])
                ret += 1
        return ret

