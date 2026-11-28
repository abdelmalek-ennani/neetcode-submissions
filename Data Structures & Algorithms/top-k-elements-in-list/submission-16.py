class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1st solution
        # seen = {}
        # a = 0
        # b = len(nums) - 1
        # while a <= b: # O(n)
        #     seen[nums[a]] = seen.get(nums[a], 0) + 1
        #     seen[nums[b]] = seen.get(nums[b], 0) + 1
        #     a += 1
        #     b -= 1
        
        # return sorted(seen, key=lambda x: seen[x], reverse=True)[:k]


       # 2nd solution
        seen = Counter(nums)
        return heapq.nlargest(k, seen, key=seen.get)