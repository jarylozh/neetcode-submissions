class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start,end = 0,0
        bs,be = 0, 0
        st = set()
        if len(s) == 1:
            return 1

        for c in s:
            if c not in st:
                st.add(c)
            else:
                if end - start >= be - bs:
                    be = end
                    bs = start

                while True:
                    if c == s[start]:
                        start+=1
                        break
                    else:
                        st.discard(s[start])
                        start += 1
            end += 1
        if end - start > be - bs:
            bs = start
            be = end
            
        return len(s[bs:be])
    
    