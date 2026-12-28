class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        best, curr = 0, 0
        left, right = 0, 0
        #bb r1, c1
        while right < len(s):
            while s[right] in seen:
                seen.remove(s[left])
                curr -= 1
                left += 1
            seen.add(s[right])
            right += 1
            curr += 1
            best = max(curr, best)
        return best

            


        