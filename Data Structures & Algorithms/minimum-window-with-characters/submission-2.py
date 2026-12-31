class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need, have = {}, {}
        satisfied = 0
        beginning = 0
        best_beginning, best_end = 0, 0
        best_length = float("inf")

        for char in t:
            need[char] = need.get(char, 0) + 1
        
        for i in range(len(s)):
            have[s[i]] = have.get(s[i], 0) + 1
            if s[i] in need and have[s[i]] == need[s[i]]:
                satisfied += 1
            while satisfied == len(need):
                if i - beginning < best_length:
                    best_end, best_beginning = i, beginning
                    best_length = i - beginning
                out = s[beginning]
                have[out] -= 1
                beginning += 1
                if out in need and have[out] < need[out]:
                    satisfied -= 1
                if have[out] == 0:
                    del(have[out])
                    
        return "" if best_length == float("inf") else s[best_beginning:best_end+1]
                    
                    



