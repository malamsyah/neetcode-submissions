class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s = {}
        for i, v in enumerate(nums):
            t = target - v
            exist = s.get(t)
            if exist != None:
                return [exist, i]
            s[v] = i

        return []
