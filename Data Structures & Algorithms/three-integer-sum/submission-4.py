"""
Sorting takes O(n log n) time. For each of the O(n) possible starting elements, the two-pointer search takes at most O(n) time, including duplicate skipping. Therefore, the overall time complexity is O(n²). Auxiliary space is O(n) due to Python's sorting algorithm, excluding the returned triplets.
"""

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []

        for i in range(len(nums) - 2):
            if nums[i] > 0:
                break
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1

            while l < r:
                total = nums[i] + nums[l] + nums[r]

                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

        return res