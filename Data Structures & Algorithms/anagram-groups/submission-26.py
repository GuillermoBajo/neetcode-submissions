from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_words = defaultdict(list)
        for ind, word in enumerate(strs):
            key = "".join(sorted(word))
            sorted_words[key].append(word)

        return list(sorted_words.values())


         