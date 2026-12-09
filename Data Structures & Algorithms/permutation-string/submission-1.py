class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)> len(s2):
            return False
        s1Count = {}
        for char in s1: 
            if char in s1Count:
                s1Count[char]+=1
            else:
                s1Count[char] =1 
        s2Count = {}
        for i in range(len(s1)):
            if s2[i] in s2Count:
                s2Count[s2[i]] +=1
            else:
                s2Count[s2[i]] =1
        print(s1Count, s2Count)
        if s1Count == s2Count:
            return True
        L = 0 
        for R in range(len(s1), len(s2)):
            s2Count[s2[R]] = 1 + s2Count.get(s2[R], 0)
            
            # Remove old left character
            s2Count[s2[L]] -= 1
            if s2Count[s2[L]] == 0:
                del s2Count[s2[L]]
            L += 1

            if s1Count == s2Count:
                return True
            
        return s1Count==s2Count
