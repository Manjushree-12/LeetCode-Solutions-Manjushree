class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        sum=0
        if len(nums)<2 : return nums[0]
        max_sum=-math.inf
        for num in nums:
            sum+=num
            max_sum=max(max_sum,sum)
            if sum < 0:
                sum=0
        return max_sum