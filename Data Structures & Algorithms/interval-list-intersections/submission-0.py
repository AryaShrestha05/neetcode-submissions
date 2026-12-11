class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        x,y = 0,0 
        res = []
        while x != len(firstList) and y != len(secondList):
            start = max(firstList[x][0], secondList[y][0])
            end = min(firstList[x][1], secondList[y][1])
            if (start <= end):
                res.append([start, end])
            if (firstList[x][1] <= secondList[y][1]):
                x += 1
            else:
                y += 1
        
        return res
        
        
        
            
        