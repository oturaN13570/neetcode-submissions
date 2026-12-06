class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        ordered = sorted(intervals)
        mergedList = []
        

        for start, end in ordered:
            if not mergedList:
                mergedList.append([start,end])
                continue

            if start <= mergedList[-1][1]:    
                mergedList[-1][1] = max(mergedList[-1][1], end)
            else:
                mergedList.append([start,end])

        return mergedList