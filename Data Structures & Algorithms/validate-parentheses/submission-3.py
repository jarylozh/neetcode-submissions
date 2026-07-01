class Solution:
    def isValid(self, s: str) -> bool:
        m = {
            "(": ")",
            "{": "}",
            "[": "]"
        }
        open_options = ["(", "{", "["] 
        h = []

        for c in s:
            if c in open_options:
                h.append(c)
            else:
                if len(h) == 0:
                    return False
                k = h.pop()
                if k and c != m[k]:
                    return False

        return True if not h else False
                



        