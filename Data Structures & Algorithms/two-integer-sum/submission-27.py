class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # seen = {}
        # for idx,number in enumerate(nums):
        #     compliment = target - number

        #     if compliment in seen:
        #         return [seen[compliment],idx]
            
        #     seen[number] = idx

        for idx, val in enumerate(nums):
            if target - val in nums[idx+1:]: # 5
                return [idx, nums[idx+1:].index(target - val) +idx + 1]

