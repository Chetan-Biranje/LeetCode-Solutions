"""Practice implementation: https://leetcode.com/problems/two-sum/.
Time: O(n). Space: O(n). Submission status: unverified.
"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for index, value in enumerate(nums):
            complement = target - value
            if complement in seen:
                return [seen[complement], index]
            seen[value] = index
        return []
