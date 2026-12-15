from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_words = defaultdict(list)
        for ind, word in enumerate(strs):
            key = "".join(sorted(word))
            sorted_words[key].append(ind)

        result = []
        for value in sorted_words.values():
            curr_list = []
            for ind in value:
                curr_list.append(strs[ind])
            result.append(curr_list)
        return result


         