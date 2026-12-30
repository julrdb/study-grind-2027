"""Container With Most Water (Hello Interview).

Pattern: Opposite-Ends Two Pointers & Pair-Grid Elimination.

Interview Explanation:
    Checking every pair of walls is O(n^2) brute force. Instead, I start `left`
    and `right` at the widest bounds and move the shorter wall inward—each step
    eliminates an entire row or column of worse pairs, giving O(n) time and
    O(1) extra space.

Complexity:
    Time: O(n) — each pointer moves inward at most once per element.
    Space: O(1) — only constant scalar variables used.
"""

from typing import List


class Solution:
    def max_area(self, walls: List[int]) -> int:
        left, right = 0, len(walls) - 1
        curr_max = 0

        while left < right:
            w = right - left
            h = min(walls[left], walls[right])
            curr_area = w * h
            curr_max = max(curr_max, curr_area)

            if walls[left] < walls[right]:
                left += 1
            else:
                right -= 1

        return curr_max


if __name__ == "__main__":
    sol = Solution()
    assert sol.max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert sol.max_area([1, 1]) == 1
    print("container_with_most_water: all checks passed")
