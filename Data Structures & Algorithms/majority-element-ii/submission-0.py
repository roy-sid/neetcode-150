class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)
        ans = []
        threshold = n//3
        
        nums2 = sorted(nums)
        
        counter  = 1
        for i in range(1,n+1):
            if i<n and nums2[i-1] == nums2[i]:
                counter += 1
                
            else:
                if counter>threshold:
                    ans.append(nums2[i-1])
                counter = 1
        return ans

        