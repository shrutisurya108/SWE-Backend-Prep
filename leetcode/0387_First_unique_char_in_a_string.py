class Solution:
    def firstUniqChar(self, s: str) -> int:

        # Approach 1: Time complexity = O(n), 1 loop that runs n=len(s)
        # + 1 loop that runs through the dict which runs at most n times
        # Space complexity = O(n), to store the char_dict
        char_dict = {}
        for i in range(len(s)):
            ch = s[i]
            if ch not in char_dict:
                char_dict[ch] = [i,1]
            else:
                char_dict[ch][1] += 1
        for k,v in char_dict.items():
            if v[1] == 1:
                return v[0]
        return -1

        # Could not find a solution with O(1) space