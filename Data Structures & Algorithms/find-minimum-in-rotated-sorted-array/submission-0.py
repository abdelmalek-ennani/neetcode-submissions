class Solution:
    def findMin(self, nums: List[int]) -> int:
        max_n = max(nums)
        idx_max = nums.index(max_n)
        ln_arr = len(nums) - 1
        if idx_max == ln_arr:
            return nums[0]
        
        return nums[idx_max + 1]
