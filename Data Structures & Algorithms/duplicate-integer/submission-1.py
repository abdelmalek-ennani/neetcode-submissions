class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_val = set()
        for _ in nums:
            if _ in set_val:
                return True
            set_val.add(_)
        return False

        