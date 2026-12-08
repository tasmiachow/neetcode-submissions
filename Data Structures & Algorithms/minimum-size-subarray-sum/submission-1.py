class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        currSum = 0 
        L = 0 
        res = float('inf')
        for R in range(len(nums)):
            currSum+=nums[R]
            while currSum >= target:
                res = min(res, R-L+1)
                currSum-=nums[L]
                L+=1
            
        return res if res!=float('inf') else 0
