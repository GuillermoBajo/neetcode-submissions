class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        need, have = {}, {}
        k, n = len(s1), len(s2)

        if n < k:
            return False

        for i in range(k):
            need[s1[i]] = need.get(s1[i], 0) + 1

        for i in range(n):
            have[s2[i]] = have.get(s2[i], 0) + 1
            
            if i+1 < k:
                continue
            
            if have == need:
                return True
            have[s2[i-k+1]] -= 1
            if have[s2[i-k+1]] == 0:
                del(have[s2[i-k+1]])
        
        return False
            


