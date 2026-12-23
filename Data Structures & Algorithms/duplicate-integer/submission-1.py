class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for i, v in enumerate(nums):
            ok = v in seen
            if ok:
                return True
            seen.add(v)
        return False
        