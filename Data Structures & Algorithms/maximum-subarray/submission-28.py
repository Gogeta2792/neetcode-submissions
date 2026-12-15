class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr, max_sum = 0, nums[0]

        for num in nums:
            if curr < 0:
                curr = 0
            curr += num
            max_sum = max(max_sum, curr)
            

        return max_sum