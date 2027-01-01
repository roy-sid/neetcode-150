class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_end = nums[0]
        min_end = nums[0]
        ans = nums[0]
        if len(nums) == 1:
            return nums[0]
        for i in range(1,len(nums)):
            v1 = nums[i]
            v2 = nums[i]*max_end
            v3 = nums[i]*min_end
            max_end = max(v1, max(v2,v3))
            min_end = min(v1, min(v2,v3))
            ans = max(ans, max_end, min_end)
        return ans
        