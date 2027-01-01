class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        ans = 0
        max_left = [0] * n
        max_right = [0] * n

        max_right[n-1] = 0
        m = 0
        for i in range(n - 2, -1, -1):
            m = max(m, height[i + 1])
            max_right[i] = m
        # print(max_right)

        max_left[0] = 0
        m = 0
        for i in range(1, n):
            m = max(m, height[i - 1])
            max_left[i] = m

        # print(max_left)

        for i in range(1, n):
            curr = min(max_left[i], max_right[i]) - height[i]
            if curr > 0:
                ans += curr

        return ans
        