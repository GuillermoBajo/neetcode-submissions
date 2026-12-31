class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        curr_length, max_length = 0, 0
        left = 0

        for i in range(len(s)):
            while s[i] in seen:
                seen.remove(s[left])
                left += 1
                curr_length -= 1

            seen.add(s[i])
            curr_length += 1
            max_length = max(max_length, curr_length)
        
        return max_length




        