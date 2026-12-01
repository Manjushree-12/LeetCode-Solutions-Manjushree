class Solution:
    def singleNumber(self, nums: list[int]) -> int:

        freq={}
        for num in nums:
            freq[num]=freq.get(num,0)+1

        for i in freq:
            if freq.get(i,0)==1:
                return i
        return -1
        