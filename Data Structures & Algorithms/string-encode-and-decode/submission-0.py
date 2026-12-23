class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []
        for word in strs:
            for c in word:
                res.append(c)
            res.append("ñ")
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []
        word = []
        for c in s:
            if c == "ñ":
                res.append("".join(word))
                word = []
            else:
                word.append(c)
        return res