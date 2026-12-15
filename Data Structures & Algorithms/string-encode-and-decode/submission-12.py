class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for elem in strs:
            curr_len = len(elem)
            res += (str(curr_len).zfill(3))
            res +=(elem)
        return res

        #[ab, 10] -> 002ab00210

    def decode(self, s: str) -> List[str]:
        result = []
        j = 0
        while j < len(s):
            curr_len = int(s[j:j+3])
            result.append(s[j+3:j+3+curr_len])
            j = j+3+curr_len
        return result


