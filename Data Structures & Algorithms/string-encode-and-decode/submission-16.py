class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            length = len(word)
            res += str(length).zfill(3)
            res += word
        return res

    def decode(self, s: str) -> List[str]:
        i = 0
        res = []
        #005hello005hello
        while i < len(s):
            length = int(s[i:i+3])
            word = s[i+3:i+3+length]
            res.append(word)
            i = i+length+3
        return res
