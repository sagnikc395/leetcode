class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s1 = "".join(sorted(c for c in s if c.isalnum()))
        t1 = "".join(sorted(c for c in t if c.isalnum()))
        if s1 == t1: 
            return True 
        return False
        