class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        n = len(nums)

        if n == 0:
            return 0

        current_max = nums[0]
        current_min = nums[0]
        max_product = nums[0]

        for index in range(1, n):
            current_value = nums[index]

            # Preserve previous maximum and minimum products.
            previous_max = current_max
            previous_min = current_min

            # Calculate the new maximum product.
            current_max = max(
                current_value,
                previous_max * current_value,
                previous_min * current_value
            )

            # Calculate the new minimum product.
            current_min = min(
                current_value,
                previous_max * current_value,
                previous_min * current_value
            )

            # Update the global maximum product.
            max_product = max(max_product, current_max)

        return max_product