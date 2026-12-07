class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        s_set = set(s)
        t_set = set(t)
        zip_set = set(zip(s,t))
        return len(s_set) == len(t_set) == len(zip_set)
        # Time complexity = O(n) to create the zip, and then make a set from it
        # Space complexity = O(n) to store zip_set
