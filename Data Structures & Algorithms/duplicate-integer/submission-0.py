class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        length = len(nums)
        if length <= 1: return False
        seen = []
        for i in range(length):
            num = nums[i]
            if num in seen: return True
            seen.append(num)
        return False