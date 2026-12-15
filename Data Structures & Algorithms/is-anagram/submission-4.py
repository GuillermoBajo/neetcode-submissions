class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dict_s = {}
        dict_t = {}
        for index in range(len(s)):
            dict_s[s[index]] = dict_s.get(s[index], 0) + 1
            dict_t[t[index]] = dict_t.get(t[index], 0) + 1

        return dict_s == dict_t
        