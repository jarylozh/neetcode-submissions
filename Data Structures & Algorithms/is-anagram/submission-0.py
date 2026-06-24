class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        m1 = {}
        m2 = {}
        for i in range(len(s)):
            if s[i] not in m1:
                m1[s[i]] = 1
            else:
                m1[s[i]] += 1

            if t[i] not in m2:
                m2[t[i]] = 1
            else:
                m2[t[i]] += 1

        for c in s:
            if c not in m2:
                return False
        
            if m1[c] != m2[c]:
                return False

        return True
            

            
            
            

        
        