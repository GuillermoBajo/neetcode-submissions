from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            sortedElem = "".join(sorted(word))
            groups[sortedElem].append(word)
        return list(groups.values())