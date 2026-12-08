class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        leftCalc = [0 for _ in range(len(nums))]
        rightCalc = [0 for _ in range(len(nums))]

        total = []
        for i in range(len(nums)):
            if i == 0:
                leftCalc[i] = 1
                continue
            else:
                leftCalc[i] = nums[i-1]*leftCalc[i-1]
        
        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1:
                rightCalc[i] = 1
                continue
            else:
                rightCalc[i] = nums[i+1]*rightCalc[i+1]

        
        for i in range(len(nums)):
            total.append(leftCalc[i]*rightCalc[i])
            

        return total