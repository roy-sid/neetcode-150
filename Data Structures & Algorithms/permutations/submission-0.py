class Solution:
    def helper(self,n: int, idx: int, nums: List[int], ans: List[List[int]])-> List[List[int]]:
        if idx == n:
            ans.append(nums.copy())
            return 
        for i in range(idx,n):
            nums[idx] , nums[i] = nums[i], nums[idx]
            
            self.helper(n,idx+1,nums,ans)
            nums[idx] , nums[i] = nums[i], nums[idx]
            
            

            

    def permute(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = []
        self.helper(n,0,nums,ans)
        return ans