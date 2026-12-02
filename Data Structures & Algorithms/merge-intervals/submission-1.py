class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        currinterval = intervals[0]
        ret = []
        for i in range(1, len(intervals)):
            if (intervals[i][0] <= currinterval[1]):
                currinterval[1] = max(currinterval[1], intervals[i][1])
            else:
                ret.append(currinterval)
                currinterval = intervals[i]
        ret.append(currinterval)
        return ret
        