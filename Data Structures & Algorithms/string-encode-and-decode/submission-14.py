class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            size_word = len(word)
            res += str(size_word).zfill(3)
            for char in word:
                res += char
        return res
            #005hello005world
            

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        while i < len(s):
            size_word = int(s[i:i+3])
            i = i+3
            curr = ""
            for j in range(size_word):
                curr += s[i+j]
            i = i + size_word
            res.append(curr)
        return res

