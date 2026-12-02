class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)

        if n <= 1:
            return

        pivot = n - 2

        # Find the rightmost pivot.
        while pivot >= 0 and nums[pivot] >= nums[pivot + 1]:
            pivot -= 1

        # If no pivot exists, reverse the entire array.
        if pivot < 0:
            nums.reverse()
            return

        # Find the rightmost element greater than the pivot.
        successor = n - 1

        while nums[successor] <= nums[pivot]:
            successor -= 1

        # Swap pivot and successor.
        nums[pivot], nums[successor] = nums[successor], nums[pivot]

        # Reverse the suffix.
        nums[pivot + 1:] = reversed(nums[pivot + 1:])