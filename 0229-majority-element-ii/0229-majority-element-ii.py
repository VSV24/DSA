class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        threshold = len(nums) // 3
        frequency: dict[int, int] = {}
        answer: list[int] = []

        # Count the frequency of each element.
        for value in nums:
            frequency[value] = frequency.get(value, 0) + 1

        # Sort elements in ascending order.
        ordered_frequency = dict(sorted(frequency.items()))

        # Find elements appearing more than n/3 times.
        for value, count in ordered_frequency.items():
            if count > threshold:
                answer.append(value)

            if len(answer) == 2:
                break

        return answer