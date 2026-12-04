class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d_strs = dict()
        for s in strs:
            sorted_s = ''.join(sorted(s))
            if sorted_s in d_strs:
                d_strs[sorted_s].append(s)
            else: 
                d_strs[sorted_s] = [s]
        return [v for v in d_strs.values()]