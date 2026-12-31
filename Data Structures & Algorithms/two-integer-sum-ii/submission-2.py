class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        # for i, num in enumerate(numbers):
        #     l = 0
        #     r = len(numbers)
        #     while l < r:
        #         m = int(l + (r - l) / 2)
        #         if num + numbers[m] == target:
        #             return [num, numbers[m]]
                
        #         if num + numbers[m] > target:
        #             r = m 
        #         else:
        #             l = m

        l = 0
        r = len(numbers) - 1
        while l < r:
            c = numbers[l] + numbers[r]
            if c == target:
                return [l + 1, r + 1]
            elif c > target:
                r -= 1
            else:
                l += 1

        return [-1, -1]
        