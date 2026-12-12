class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:

        intervals = sorted(intervals)
        new = [intervals[0]]
        
        for i in range(1, len(intervals)):
            if new[-1][1] >= intervals[i][0]:
                new[-1] = [min(new[-1][0], intervals[i][0]), max(intervals[i][1], new[-1][1])]
            else:
                new.append(intervals[i])

        return new
            
