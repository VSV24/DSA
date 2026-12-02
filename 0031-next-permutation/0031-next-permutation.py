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

        successor = pivot + 1

        # Find the smallest value greater than the pivot.
        for index in range(pivot + 1, n):
            if nums[index] > nums[pivot] and nums[index] <= nums[successor]:
                successor = index

        # Swap pivot and successor.
        nums[pivot], nums[successor] = nums[successor], nums[pivot]

        # Reverse the suffix to get the smallest permutation.
        nums[pivot + 1:] = reversed(nums[pivot + 1:])