
class Solution:
    
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
         i = 0
         j = 0
         arr = []
         print(s)
         while i < len(s):
            if s[j] != "#":
                j += 1
            else:
                print(s[i:j])
                l = int(s[i:j])
                start = j + 1
                end = start + l
                arr.append(s[start:end])
                i = j = end
                               
         return arr


               
        
                


