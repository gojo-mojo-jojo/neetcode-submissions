class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        lut = {}
        for n in strs:
            sorted_n = sorted(n)
            joined_n = "".join(sorted_n)
            lut.setdefault(joined_n, []).append(n)

        return list(lut.values())



