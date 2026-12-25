class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ",".join([str(len(s)) for s in strs])
        
        if not strs:
            return ""

        res += "#"

        for s in strs:
            res += s
        print(res)
        return res
        

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        
        lens = []
        length = ""
        for i, char in enumerate(s):
            if char == "#":
                s = s[i+1:]
                break
            elif char == ",":
                lens.append(int(length))
                length = ""
                continue
            else:
                length += char
        lens.append(int(length))
        res = []

        for l in lens:
            res.append(s[:l])
            s = s[l:]
        
        return res
