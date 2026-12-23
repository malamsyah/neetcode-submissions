import io

class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return ""
        
        buff = io.StringIO()
        for s in strs:
            buff.write(f"{len(s)}#{s}")
        res = buff.getvalue()
        buff.close()
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        if s == "":
            return []

        ls = len(s)
        i = 0
        while i < ls:
            delim_idx = s.find('#', i)
            length = int(s[i:delim_idx])
            content = s[delim_idx + 1 : delim_idx + 1 + length]
            res.append(content)
            i = delim_idx + 1 + length
            # print(res)
        # print(res)
        return res


