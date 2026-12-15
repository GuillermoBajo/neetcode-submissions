class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""
        for fragment in strs:
            result += str(len(fragment)) + "#" + fragment
        return result

        "encode([cat,dog]) te daría 3#cat10#potatochip3#dog"
                                    
                                    

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = i
            currentLength = ""
            while s[j].isdigit():
                currentLength += s[j]
                j += 1
                
            currentFrag = ""
            for k in range(j+1, j+int(currentLength)+1):
                currentFrag += s[k]
            result.append(currentFrag)
            i = j + 1 + int(currentLength) 
        return result



                





