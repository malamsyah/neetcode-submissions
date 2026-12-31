class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        nums_set = set(nums)
        
        m = 1
        for v in nums_set:
            if v - 1 in nums_set:
                continue
            
            c = 1
            while v + c in nums_set:
                c += 1
            m = max(m, c)
            
        
        return m
        