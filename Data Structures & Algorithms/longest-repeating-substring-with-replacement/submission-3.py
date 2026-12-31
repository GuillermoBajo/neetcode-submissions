class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        curr_length, max_length = 0, 0
        left = 0

        for i in range(len(s)):
            seen[s[i]] = seen.get(s[i], 0) + 1
            curr_length += 1
            max_reps = max(seen.values())

            while not curr_length - max_reps - k <= 0:
                seen[s[left]] -= 1
                if seen[s[left]] == 0:
                    del(seen[s[left]])
                curr_length -= 1
                left += 1

            max_length = max(max_length, curr_length)

        return max_length
