class Solution:
    def helper(self, n: int, idx: int, nums: List[int], diary: List[int], ans: List[List[int]]):
        
        if idx == n:
            ans.append(diary.copy())                    
            return
        
        #take
        diary.append(nums[idx])
        self.helper(n,idx+1,nums,diary,ans)
        diary.pop()

        #not take
        while idx+1<n and nums[idx] == nums[idx+1]:
            idx += 1
        self.helper(n,idx+1,nums,diary,ans)
        
        
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort() 
        n = len(nums)
        diary = []
        ans = []
        self.helper(n,0,nums,diary,ans)
        return ans