class Solution:
    def maxRotateFunction(self, nums: list[int]) -> int:
        n = len(nums)
        summy = sum(i * x for i, x in enumerate(nums))
        best_sum = summy
        total = sum(nums)

        for i in range(1, n):
            summy += total - n * nums[n - i]
            best_sum = max(best_sum, summy)
        return best_sum
