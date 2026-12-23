class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ''
        
        res = ''
        lenOfRes = len(s) + 1
        seenMap = {}
        L = 0 
        for letter in t:
            if letter in seenMap:
                seenMap[letter] +=1
            else:
                seenMap[letter] = 1
        copyMap = seenMap.copy()
        for R in range(len(s)):
            if s[R] in t:
                copyMap[s[R]] -=1
                while all(v<=0 for v in copyMap.values()):
                    if R+1 - L < lenOfRes:
                        res = s[L:R+1]
                        lenOfRes = len(res)
                    if s[L] in t:
                        copyMap[s[L]]+=1
                    L+=1
        if not res:
            return ''
        
        return res

       


