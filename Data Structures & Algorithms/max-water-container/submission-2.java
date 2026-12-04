class Solution {
    public int maxArea(int[] heights) {
        int left = 0;
        int right = heights.length - 1;
        int maxWater = 0;
        while (left < right){
            int width = right - left;
            int height = Math.min(heights[right], heights[left]);
            int currentArea = width * height;
            if (currentArea > maxWater) {
                maxWater = currentArea;
            }
            else {
                if (heights[left] > heights[right]){
                    right--;
                }
                else{
                    left++;
                }

            }
        }
        return maxWater;
    }
}
