class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_dict, s2_dict = {}, {}
        n, k = len(s2), len(s1)
        curr_count = 0

        for j in range(k):
            s1_dict[s1[j]] = s1_dict.get(s1[j], 0) + 1

        for i in range(n):
            s2_dict[s2[i]] = s2_dict.get(s2[i], 0) + 1
            curr_count += 1

            if curr_count == k:
                if s1_dict == s2_dict:
                    return True
                else:
                    s2_dict[s2[i-k+1]] -= 1
                    curr_count -= 1
                    if  s2_dict[s2[i-k+1]] == 0:
                        del(s2_dict[s2[i-k+1]])
            
        return False
                    
                    


            


