class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_copy = set(nums)

        return True if len(nums) != len(set_copy) else False