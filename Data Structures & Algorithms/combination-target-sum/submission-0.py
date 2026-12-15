class Solution:
    def helper(self, candidates: list[int], n: int, idx: int, target: [int], diary: List[int], ans: List[List[int]], sum: int):
        if idx == n:
            if sum == target:
                ans.append(diary.copy())
            return
        
        
        
        if(sum <= target):
            diary.append(candidates[idx])
            sum = sum+candidates[idx]
            self.helper(candidates, n, idx, target, diary,ans,sum)
            diary.pop()
            sum -= candidates[idx]
            
        self.helper(candidates, n, idx+1, target, diary, ans, sum)

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        diary = []
        ans = []
        self.helper(candidates, n, 0, target, diary,ans,0)
        return ans

        