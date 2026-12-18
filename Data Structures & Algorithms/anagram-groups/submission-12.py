class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_strs = []
        word_map = defaultdict(list)

        for w in strs:
            sorted_strs.append("".join(sorted(w)))

        for i, w in enumerate(sorted_strs):
            word_map[w].append(strs[i])
        
        res = []
        for k, v in word_map.items():
            res.append(v)
        
        return res
