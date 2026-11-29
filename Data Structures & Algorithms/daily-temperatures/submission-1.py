class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stk = []

        for i, temp in enumerate(temperatures):
            while stk and temp > temperatures[stk[-1]]:
                idx = stk.pop()
                res[idx] = i - idx
            stk.append(i)
        
        return res