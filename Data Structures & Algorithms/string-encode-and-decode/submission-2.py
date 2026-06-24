START_DELIMETER = chr(258)

class Solution:
    
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{START_DELIMETER}{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        arr = []
        
        for idx, ss in enumerate(s.split(START_DELIMETER)):
            if idx == 0: continue
            arr.append(ss)
        
        return arr
                


