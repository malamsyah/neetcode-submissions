class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        print(nums)
        n = len(nums)
        ans = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            target = -nums[i]
            j = i + 1
            k = n - 1
            while j < k:
                # if i == j:
                #     j += 1
                #     break
                # if i == k:
                #     k -= 1
                #     break
                
                res = nums[j] + nums[k]
                # print(target, res)
                if res == target:
                    ans.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                elif res > target:
                    k -= 1
                else:
                    j += 1
        
        return ans
        