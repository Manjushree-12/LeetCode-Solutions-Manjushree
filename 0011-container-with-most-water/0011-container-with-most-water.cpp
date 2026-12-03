class Solution {
public:
    int maxArea(vector<int>& height) {
        int Max_area=0;
        int left=0;
        int right= height.size()-1;

        while(left<right)
        {
            int width=right-left;
            int current_area=min(height[left],height[right])*width;

            Max_area=max(Max_area,current_area);
            if(height[left]<height[right])
            {
                left++;
            }
            else
            {
                right--;
            }
        }
        return Max_area;
    }
};