class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_sum = nums[0]
        max_sum = nums[0]

        for index in range(1, len(nums)):
            current_sum = max(
                nums[index],
                current_sum + nums[index]
            )

            if current_sum > max_sum:
                max_sum = current_sum

        return max_sum