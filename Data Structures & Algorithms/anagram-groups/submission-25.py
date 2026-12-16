from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagDict = defaultdict(list)

        for elem in strs:
            characters = [0] * 26
            for char in elem:
                characters[ord(char) - ord('a')] +=1
            anagDict[tuple(characters)].append(elem)
        
        return list(anagDict.values())



        