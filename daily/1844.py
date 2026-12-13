class Solution:
    def replaceDigits(self, s: str) -> str:
        out = []
        for i in range(0, len(s), 2):
            out.append(s[i])
            if i + 1 < len(s):
                out.append(chr(97 + (ord(s[i]) + int(s[i + 1]) - 97) % 26))
        return "".join(out)