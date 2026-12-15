class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                curr = nums[l] + nums[r]
                if curr == -num:
                    res.append([nums[l], nums[r], num])
                    l += 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
                elif curr < -num:
                    l += 1
                else:
                    r -= 1
        
        return res