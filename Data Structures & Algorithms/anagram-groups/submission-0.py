from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # for each item sort them into a string and map count 
        groups = defaultdict(list)

        for string in strs:
            key = "".join(sorted(string))
            groups[key].append(string)
        
        return list(groups.values())

        
        