class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        def twoSum( numbers, target):
            left = 0
            right  = len(numbers) - 1
            output = []
            
            while left < right:
                if numbers[left] + numbers[right] == target:
                    output.append([numbers[left], numbers[right]]) 
                
                if numbers[left] + numbers[right] > target:
                    right -= 1
                else:
                    left += 1
                    
            return output
        

        output = []
        nums = sorted(nums)
        for i in range(len(nums)):
            target = 0 - nums[i]
            res = twoSum([nums[j] for j in range(len(nums)) if j != i], target)
            if res:
                for s in res:
                    s.insert(0, nums[i])
                    s = sorted(s)
                    if s not in output:
                        output.append(s)
        
        return output
