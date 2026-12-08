class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashSum = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hashSum:
                return [hashSum[diff],i]

            hashSum[nums[i]] = i
