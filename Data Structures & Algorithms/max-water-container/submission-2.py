class Solution:
    def maxArea(self, heights: List[int]) -> int:
        output = 0
        left = 0
        right = len(heights) - 1
        while left <= right:
            min_hight = min(heights[left], heights[right])
            s = ( right - left) * min_hight

            if s > output:
                output = s
            
            if min_hight == heights[left]:
                left +=1
            else:
                right -= 1

        return output