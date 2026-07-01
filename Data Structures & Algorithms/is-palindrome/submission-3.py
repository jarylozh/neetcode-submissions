class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        ts = "".join(c.lower() for c in s if c.isalnum())
        l = 0
        r = len(ts) - 1

        while l <= r:
    
            if ts[l] != ts[r]:
                return False

            l += 1
            r -= 1
            
        return True