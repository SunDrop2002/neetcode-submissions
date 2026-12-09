class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] *n
        stack = []
        counter = 0
        last_index = 0
        for i in range(n):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                index = stack.pop()
                days  = i - index
                res[index] = days
            stack.append(i)
        return res


