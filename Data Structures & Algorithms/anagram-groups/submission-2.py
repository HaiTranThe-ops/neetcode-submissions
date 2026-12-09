class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dct = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in dct.keys():
                dct[key] = [s]
            else:
                dct[key].append(s)
        result = []
        for ke in dct:
            result.append(dct[ke])

        return result
