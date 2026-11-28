class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right  = len(numbers) - 1
        
        while left < right:
            current = numbers[left] + numbers[right]
            if current == target:
                return [left+1, right+1]
            
            # here becaise we know the right is the biggest number
            # so when adding with smallest number that means the biggest who causes the issue
            if current > target:
                right -= 1
            else:
                left += 1
    
        