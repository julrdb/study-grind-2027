"""Two Sum — Sorted Array (Hello Interview).

Pattern: Opposite-Ends Two Pointers & Pair-Sum Elimination.

Interview Explanation:
    Checking every pair takes O(n^2) brute force and ignores that the array is
    sorted. Instead, I start `left` and `right` at opposite ends and move `left`
    up when the sum is too small or `right` down when it is too large—ruling out
    a full row or column each step for O(n) time and O(1) space (assuming sorted
    input).

Complexity:
    Time: O(n) — assumes `nums` is already sorted (sorting first would be O(n log n)).
    Space: O(1) — constant pointer variables only.
"""

from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> bool:
        left, right = 0, len(nums) - 1

        while left < right:
            current_sum = nums[left] + nums[right]
            if current_sum == target:
                return True

            if current_sum < target:
                left += 1
            else:
                right -= 1

        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.twoSum([1, 3, 4, 6, 8, 10, 13], 13) is True
    assert sol.twoSum([1, 3, 4, 6, 8, 10, 13], 15) is False
    assert sol.twoSum([], 5) is False
    assert sol.twoSum([7], 14) is False
    print("two_sum_sorted: all checks passed")
