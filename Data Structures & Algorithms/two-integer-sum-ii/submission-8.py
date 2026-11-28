class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right  = len(numbers) - 1
        
        while left < right:
            current = numbers[left] + numbers[right]
            if current == target:
                return [left+1, right+1]
            
            # too big: drop right (largest). too small: drop left (smallest).
            # as we know the array is sorted
            if current > target:
                right -= 1
            else:
                left += 1

        return []
    
        