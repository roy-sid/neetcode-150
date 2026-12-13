class Solution:
    def backtrack(self, count: int, n: int, temp: List[int], res: List[List[int]], nums: List[int]):
        if count == n:
            res.append(temp.copy())
            return

        #take
        temp.append(nums[count])
        self.backtrack(count+1, n, temp, res, nums)
        temp.pop()


        #not take
        self.backtrack(count+1, n, temp, res, nums)




    def subsets(self, nums: list[int]) -> list[list[int]]:
        temp = []
        res = []
        self.backtrack(0,len(nums), temp, res, nums)
        return res
        