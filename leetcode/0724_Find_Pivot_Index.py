class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        ls = 0
        for ind, i in enumerate(nums):
            rs = total-ls-i
            if ls==rs:
                return ind
            ls += i
        return -1

# Time complexity = O(n) to iterate over nums list
# Space complexity = O(1)