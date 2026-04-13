class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for num in nums:
            if (target - num) in nums:
                try:
                    return [nums.index(num), nums.index(target-num, nums.index(num) + 1)]
                except ValueError:
                    continue
        return []

      