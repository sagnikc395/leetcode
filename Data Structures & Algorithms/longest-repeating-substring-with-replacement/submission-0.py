class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # build a hashmap of freq count of chars and
        longest = 0 
        l= 0 
        counts = [0] * 26 

        for r in range(len(s)):
            # ascii conversion 
            counts[ord(s[r]) - 65] += 1

            # check validity of window 
            while (r-l+1) - max(counts) > k:
                counts[ord(s[l])- 65] -= 1
                l += 1
            
            # longest is the longest of current and the window length
            longest = max(longest, (r-l+1))

        return longest
              

        


        