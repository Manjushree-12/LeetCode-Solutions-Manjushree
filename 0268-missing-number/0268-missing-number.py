class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        
        n=len(nums)
        sumN= n*(n+1)//2
        sumE= sum(nums)
         
        return sumN-sumE