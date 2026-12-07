class Solution:
    def findMaxLength(self, nums):
        target = 0
        current_prefix = 0
        max_length = 0
        seen = {0:-1}

        for i in range(len(nums)):
            val = -1 if nums[i] == 0 else 1
            current_prefix += val
            needed_earlier_prefix = current_prefix - target
            if needed_earlier_prefix in seen:
                subarray_length = i - seen.get(needed_earlier_prefix)
                max_length = max(max_length, subarray_length)
            if current_prefix not in seen:
                seen[current_prefix] = i

        return max_length
# Time complexity = O(n)
# Space complexity = O(n) in worst case
# Approach: Treat every 0 as -1, so the question is now to find longest subarray with sum 0
# The seen dict stores the prefix and the first index for that prefix
# The difference in index if current prefix and needed earlier prefix gives the length of subarray
# We initialize seen with {0:-1} because without it we would miss subarrays starting at index 0
# The value of every pair in seen has to store index of that prefix, so we set index of prefix 0 to -1

# Solved this question using the hint