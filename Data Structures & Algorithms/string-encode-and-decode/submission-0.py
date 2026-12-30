class Solution:

    def encode(self, strs: List[str]) -> str:
        # encode with the length of the string and hash it out 
        temp_result = []
        for s in strs:
            temp_result.append(f"{len(s)}#{s};")
        return "".join(temp_result)

    def decode(self, s: str) -> List[str]:
        result: List[str] = []
        i = 0

        while i < len(s):
            sep = s.index("#", i)
            length = int(s[i:sep])
            start = sep + 1
            end = start + length
            result.append(s[start:end])
            i = end + 1  # skip the trailing ";"

        return result