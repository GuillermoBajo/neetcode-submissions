class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        char_counts = {}
        best, curr_length = 0, 0
        left, right = 0, 0
        if k == len(s):
            return k
        for i in range(len(s)):
            char_counts[s[i]] = char_counts.get(s[i], 0) + 1
            curr_length += 1
            if curr_length - max(list(char_counts.values())) <= k:
                best = max(best, curr_length)
                right += 1
            else:
                char_counts[s[left]] -= 1
                curr_length -= 1
                if char_counts[s[left]] == 0:
                    del (char_counts[s[left]])
                left += 1
        return best
                
                



