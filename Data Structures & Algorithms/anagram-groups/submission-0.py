class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        res = []
        for s in strs:
            ss = "".join(sorted(s))
            if ss not in m:
                m[ss] = [s]
            else:
                m[ss].append(s)
    
        arr = []
        for v in m.values():
            arr.append(v)

        return arr

        