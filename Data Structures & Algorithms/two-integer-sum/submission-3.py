class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement = dict()
        for i in range(len(nums)):
            val = target - nums[i]
            if val in complement:
                return [complement[val], i]
            complement[nums[i]] = i
