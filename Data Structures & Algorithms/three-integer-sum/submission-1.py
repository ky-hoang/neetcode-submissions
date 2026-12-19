"""
Two-pointer solution on sorted array, avoiding duplicates

Complexities:
The time complexity is O(n²). Sorting takes O(n log n), and for each fixed element, the two pointers traverse the remaining array in O(n) time. Even with the nested duplicate-skipping loops, each pointer moves in only one direction, so the overall time complexity remains O(n²).

The auxiliary space complexity is O(1) excluding sorting, or O(n) when accounting for Python's sorting algorithm. The output is excluded from auxiliary space.
"""
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums) - 2):
            if nums[i] > 0: # early termination if smallest value is positive, making three-sum = 0 impossible.
                break 
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            l, r = i + 1, len(nums) - 1
            while l < r:
                three_sum = nums[i] + nums[l] + nums[r]

                if three_sum < 0:
                    l += 1

                elif three_sum > 0:
                    r -= 1

                else:
                    res.append([nums[i], nums[l], nums[r]])
                    left_val = nums[l]
                    right_val = nums[r]
                    while l < r and nums[l] == left_val:
                        l += 1
                    while l < r and nums[r] == right_val:
                        r -= 1
        return res