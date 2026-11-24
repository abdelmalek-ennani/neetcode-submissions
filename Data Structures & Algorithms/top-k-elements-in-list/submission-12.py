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
        # seen = Counter(nums)
        # return heapq.nlargest(k, seen, key=seen.get)


       # 3nd solution
        seen = {}
        for num in nums:
            seen[num] = seen.get(num, 0) + 1

        # Step 2: Create buckets
        # NOTE: we added 1 as index start from 0 in python
        buckets = [[] for _ in range(len(nums) + 1)]

        # Step 3: Put numbers into buckets based on their frequency
        for num, freq in seen.items():
            buckets[freq].append(num)

        # Step 4: Collect the k most frequent elements
        # we start fom the end to get highest freq
        result = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)

                if len(result) == k:
                    return result
