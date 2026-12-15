from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict_words = defaultdict(list)
        for word in strs:
            counts = [0] * 26
            for c in word:
                counts[(ord(c)-ord('a'))] += 1
            dict_words[tuple(counts)].append(word)
        
        return list(dict_words.values())
            
            

        