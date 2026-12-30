"""Move Zeroes (Hello Interview).

Pattern: Fast & Slow Two Pointers (read / write).

Interview Explanation:
    A fast pointer (`read`) scans every element while a slow pointer (`write`)
    tracks the next open slot for a non-zero value. Whenever `read` finds a
    non-zero, we swap it into `nums[write]` in place and advance `write`,
    preserving relative order in O(n) time and O(1) extra space.

Complexity:
    Time: O(n) — single pass through the array.
    Space: O(1) — in-place swaps (`-> None`), no extra list allocated.
"""

from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        write = 0

        for read in range(len(nums)):
            if nums[read] != 0:
                nums[write], nums[read] = nums[read], nums[write]
                write += 1


if __name__ == "__main__":
    sol = Solution()

    case_1 = [0, 2, 0, 4, 0, 9, 5]
    sol.moveZeroes(case_1)
    assert case_1 == [2, 4, 9, 5, 0, 0, 0]

    case_2 = [0]
    sol.moveZeroes(case_2)
    assert case_2 == [0]

    print("move_zeroes: all checks passed")
