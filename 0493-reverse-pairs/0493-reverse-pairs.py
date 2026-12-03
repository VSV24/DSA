class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        arr = nums[:]
        n = len(arr)

        if n < 2:
            return 0

        return self._merge_sort(arr, 0, n - 1)

    def _merge_sort(self, arr: list[int], left: int, right: int) -> int:
        if left >= right:
            return 0

        mid = left + (right - left) // 2
        pairs = 0

        pairs += self._merge_sort(arr, left, mid)
        pairs += self._merge_sort(arr, mid + 1, right)
        pairs += self._count_cross_pairs(arr, left, mid, right)

        self._merge_sorted_halves(arr, left, mid, right)

        return pairs

    def _count_cross_pairs(self, arr: list[int], left: int, mid: int, right: int) -> int:
        pairs = 0
        right_pointer = mid + 1

        for left_pointer in range(left, mid + 1):
            while right_pointer <= right and arr[left_pointer] > 2 * arr[right_pointer]:
                right_pointer += 1

            pairs += right_pointer - (mid + 1)

        return pairs

    def _merge_sorted_halves(self, arr: list[int], left: int, mid: int, right: int) -> None:
        merged = []
        first = left
        second = mid + 1

        while first <= mid and second <= right:
            if arr[first] <= arr[second]:
                merged.append(arr[first])
                first += 1
            else:
                merged.append(arr[second])
                second += 1

        while first <= mid:
            merged.append(arr[first])
            first += 1

        while second <= right:
            merged.append(arr[second])
            second += 1

        for index in range(len(merged)):
            arr[left + index] = merged[index]