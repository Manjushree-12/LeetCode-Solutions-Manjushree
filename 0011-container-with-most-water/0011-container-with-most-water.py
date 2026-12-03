class Solution:
    def maxArea(self, height: list[int]) -> int:
        left=0
        right=len(height)-1
        max_area=0
        while left<right:
            width=right-left

            current_Area=min(height[left],height[right])*width
            max_area=max(max_area,current_Area)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return max_area
        