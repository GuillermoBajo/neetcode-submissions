class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = {}
        for i in range(len(t)):
            need[t[i]] = need.get(t[i], 0) + 1
        
        have = {}
        satisfied = 0
        best_len, best_start = float("inf"), 0
        left = 0

        for right, c in enumerate(s):
            have[c] = have.get(c, 0) + 1
            if c in need and have[c] == need[c]:
                satisfied += 1
            while satisfied == len(need):
                if right - left + 1 < best_len:
                    best_len, best_start = right - left + 1, left
                have[s[left]] -= 1
                if s[left] in need and have[s[left]] < need[s[left]]:
                    satisfied -= 1
                left += 1
        
        return "" if best_len == float("inf") else s[best_start:best_start + best_len]