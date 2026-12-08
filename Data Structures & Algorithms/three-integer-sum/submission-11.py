class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        trips = []
        for i in range(0,len(nums)):
            vals = {}
            for i2 in range(i+1, len(nums)):
                k = nums[i2]
                j = (-k) - nums[i]
                if j in vals:
                    tripsEx = sorted([nums[i], j, k])
                    if tripsEx not in trips:
                        trips.append(tripsEx)
                vals[k] = i2
            
        return trips
            
            