class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # seen = {}
        # for idx,number in enumerate(nums):
        #     compliment = target - number

        #     if compliment in seen:
        #         return [seen[compliment],idx]
            
        #     seen[number] = idx

        # this solution is O(n²)
        # for idx, val in enumerate(nums): 
        #     if target - val in nums[idx+1:]: 
        #         return [idx, nums[idx+1:].index(target - val) + idx + 1]


        seen = {}
        for idx, val in enumerate(nums):
            compliment = target - val
            if compliment in seen:
                return [seen.get(compliment), idx]

            seen[val] = idx

