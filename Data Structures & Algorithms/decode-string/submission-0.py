class Solution:
    def decodeString(self, s: str) -> str:
        str_stk = []
        cnt_stk = []
        k, curr = 0, ""

        for c in s:
            if c.isdigit():
                k = k * 10 + int(c)
            elif c == "[":
                str_stk.append(curr)
                cnt_stk.append(k)
                curr = ""
                k = 0
            elif c == "]":
                temp = curr
                cnt = cnt_stk.pop()
                curr = str_stk.pop()
                curr += temp * cnt
            else:
                curr += c
        
        return curr
        