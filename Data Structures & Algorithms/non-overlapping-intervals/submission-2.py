class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        count = 0
        last = intervals[0][1]

        for i in range(1, len(intervals)): 
            start, end = intervals[i]        
            if start < last: 
                last = min(last, end) # keep the shorter end time because longer end time can overlap 
                count += 1
            else: 
                last = end

        return count 
            