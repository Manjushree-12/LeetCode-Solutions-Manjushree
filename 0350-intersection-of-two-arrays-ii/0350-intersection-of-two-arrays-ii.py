class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:

        store={}
        intersection=[]
        for num in nums1:
            store[num]=store.get(num,0)+1

        for num in nums2:
            if store.get(num,0)>0:
                store[num]-=1
                intersection.append(num)       

        return intersection