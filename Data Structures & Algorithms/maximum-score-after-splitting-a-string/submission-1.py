class Solution:
    def maxScore(self, s: str) -> int:
        totalZero = 0 
        totalOne = 0 
        score = 0 
        for n in s:
            if n=='1':
                totalOne+=1
        for i in range(len(s)-1):
            if s[i]=='0':
                totalZero+=1
            elif s[i] =='1':
                totalOne-=1
            score = max(score, (totalZero+totalOne))
        return score