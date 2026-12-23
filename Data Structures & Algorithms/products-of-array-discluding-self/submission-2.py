class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        forward = []
        curr = 1
        for v in nums:
            curr = v * curr
            forward.append(curr)
        
        backward = []
        curr = 1
        for v in reversed(nums):
            curr = v * curr
            backward.append(curr)

        backward = list(reversed(backward))
        # print(backward)

        n = len(nums)
        res = [0] * n
        for i in range(n):
            left = forward[i - 1] if i > 0 else 1
            right = backward[i + 1] if i < n - 1 else 1
            res[i] = left * right
        return res