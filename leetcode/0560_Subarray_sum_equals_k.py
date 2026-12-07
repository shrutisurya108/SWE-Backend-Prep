class Solution:
    def subarraySum(self, nums, k):
        # Saw the solution for this one for solving, need to practice it again
        current_prefix = 0
        seen = {0:1}
        count = 0
        for i in range(len(nums)):
            current_prefix += nums[i]
            needed = current_prefix - k
            count += seen.get(needed, 0)
            seen[current_prefix] = seen.get(current_prefix, 0) + 1
        return count
        # Time complexity = O(n)
        # Space complexity = O(n)


        # Brute force approach, exceeds time limit for test cases
        # Time complexity = O(n^2), checking every possible sub array
        # Space complexity = O(1)
        # count_subarrays = 0
        # for i in range(len(nums)):
        #     s = 0
        #     for j in range(i, len(nums)):
        #         s += nums[j]
        #         if s == k:
        #             count_subarrays += 1
        # return count_subarrays