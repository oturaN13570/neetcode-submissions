class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dictNum = {
        
        }

        for num in nums:
            if num in dictNum:
                return True
            dictNum[num] = 1
        
        return False
