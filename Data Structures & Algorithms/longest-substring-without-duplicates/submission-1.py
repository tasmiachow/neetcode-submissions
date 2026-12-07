class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        currSet = set()
        L = 0
        maxSub = 0 
        for R in range(len(s)):
            while s[R] in currSet:
                currSet.remove(s[L])
                L+=1
            currSet.add(s[R])
            maxSub = max(maxSub, len(currSet))
        return maxSub
