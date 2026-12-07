class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numKey = {}
        res = []
        for i in range(len(nums)):
            numKey[nums[i]] = i 
        print(numKey) 
        
        for j in range(len(nums)):
            pair = target-nums[j]
            if pair in numKey and j!=numKey[pair]:
                return [j, numKey[pair]]
        