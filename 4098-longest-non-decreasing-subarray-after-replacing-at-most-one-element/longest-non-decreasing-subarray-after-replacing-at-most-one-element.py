
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        # Non-decreasing subarray ending at i
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                left[i] = left[i-1] + 1

        # Non-decreasing subarray starting at i
        for i in range(n-2, -1, -1):
            if nums[i] <= nums[i+1]:
                right[i] = right[i+1] + 1

        ans = max(left)

        for i in range(n):

            # Extend left subarray
            if i > 0:
                ans = max(ans, left[i-1] + 1)

            # Extend right subarray
            if i < n-1:
                ans = max(ans, right[i+1] + 1)

            # Connect both subarrays
            if 0 < i < n-1:
                if nums[i-1] <= nums[i+1]:
                    ans = max(ans, left[i-1] + 1 + right[i+1])

        return ans
