# The idea is to first find the shortest word, then iterate the array for at most every character of shortest word
# return on first mismatch or if the entire length of shortest word is iterated and matched.

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        min_length_word = strs[0]
        min_length = len(min_length_word)
        for word in strs:
            if len(word) < min_length:
                min_length = len(word)
                min_length_word = word

        if len(min_length_word) == 0:
            return ""

        lcp = ""
        for i in range(len(min_length_word)):
            ch = min_length_word[i]
            for j in strs:
                if ch == j[i]:
                    continue
                else:
                    return lcp
            lcp = "".join([lcp, ch])
        return lcp

# Time complexity = Time to find min_length_word + time to iterate over length of min_length_word * time to iterate over the list. Assume size of list = n, length of shortest word = m
# Time complexity = O(n) + O(n*m) = O(n)
# Space complexity = O(1)