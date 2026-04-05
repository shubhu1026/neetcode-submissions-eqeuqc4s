class Solution:

    def encode(self, strs: List[str]) -> str:
        encode_str = ""
        for s in strs:
            encode_str += f"{len(s)}#{s}"
        return encode_str

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            string = s[j + 1: j + 1 + length]
            res.append(string)
            i = j + 1 + length

        return res
        