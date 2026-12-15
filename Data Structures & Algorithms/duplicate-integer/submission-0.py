class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # 1. Compare set length vs the array length
        # 2. Sort, check for next int being the same

        set_num = set(nums)
        if len(set_num) == len(nums):
            return False
        else:
            return True 