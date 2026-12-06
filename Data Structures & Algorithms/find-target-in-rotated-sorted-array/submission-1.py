class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        low, high = 0, n - 1

        # Find the index of the smallest value.
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid

        offset = low
        low, high = offset, offset + n - 1

        # Search the n positions starting at the offset.
        while low <= high:
            mid = (low + high) // 2
            actual = mid % n

            if nums[actual] == target:
                return actual
            if nums[actual] < target:
                low = mid + 1
            else:
                high = mid - 1

        return -1