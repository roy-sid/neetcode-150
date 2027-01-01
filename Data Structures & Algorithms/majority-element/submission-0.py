class Solution:
    def majorityElement(self, nums):
        if len(nums) == 1:
            return nums[0]
        nums2 = sorted(nums)
        counter = 1
        max_count = -1
        maximum = -1
        for i in range(1,len(nums2)):
            if nums2[i-1] == nums2[i]:                  #  1 1 1 2 2 2 2
                counter += 1
                if counter > max_count:
                    maximum = nums2[i]
                max_count = max(max_count, counter)

            else:
                counter = 1
        return maximum


        #0,0,1,2,7,7,7,7,7
       