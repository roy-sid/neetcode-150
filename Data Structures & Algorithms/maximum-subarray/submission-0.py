class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best_ending = 0
        
        ans = -math.inf
        for i in range(len(nums)):
            #sum += nums[i]
            best_ending = max(best_ending+nums[i], nums[i])
            ans = max(ans,best_ending)
        return ans