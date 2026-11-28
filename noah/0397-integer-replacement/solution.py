from functools import lru_cache

class Solution:
    def integerReplacement(self, n: int) -> int:
        return self.helper(n, 0)

    @lru_cache()
    def helper(self, n, count):
        if (n == 1):
            return count
        if (n % 2 == 0):
            return self.helper(n/2, count+1)
        else:
            return min(self.helper((n-1)/2, count+2), self.helper((n+1)/2, count+2))