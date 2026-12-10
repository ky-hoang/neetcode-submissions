class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # idea: prefix product * suffix product (excluding the self number)
        res = []

        # prefix products
        prefix = 1
        prefix_prev = 1
        for i in range(len(nums)):
            prefix *= prefix_prev
            res.append(prefix)
            prefix_prev = nums[i]
        
        # suffix products
        suffix = 1
        for i in range(len(nums) - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        
        return res
