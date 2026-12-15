class Solution:
    def minOperations(self, boxes: str) -> List[int]:
        res = [0]*len(boxes)
        oneMap = []
        for i,n in enumerate(boxes):
            if n == '1':
                oneMap.append(i)
        
        for j in range(len(boxes)):
            totalSwaps = 0 
            for idx in oneMap:
                if j ==idx:
                    continue 
                totalSwaps += abs(j-idx)
            res[j] = totalSwaps
        return res