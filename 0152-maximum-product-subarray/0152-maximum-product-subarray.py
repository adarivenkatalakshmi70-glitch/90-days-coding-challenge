class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n=len(nums)
        prefix,suffix=1,1
        max_pro=nums[0]
        for i in range(len(nums)):
            if prefix==0:
                prefix=1
            if suffix==0:
                suffix=1
            prefix*=nums[i]
            suffix*=nums[n-1-i]
            max_pro=max(max_pro,prefix,suffix)
        return max_pro            
        