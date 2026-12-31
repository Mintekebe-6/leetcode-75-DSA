from typing import List

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = {}
        for (a, b), value in zip(equations, values):
            graph.setdefault(a, []).append((b, value))       # a / b = value
            graph.setdefault(b, []).append((a, 1 / value))   # b / a = 1 / value

        def divide(start, end):
            if start not in graph or end not in graph:   # a variable we never saw
                return -1.0
            visited = {start}
            stack = [(start, 1.0)]          # (variable, start / variable)
            while stack:
                node, product = stack.pop()
                if node == end:
                    return product
                for nxt, value in graph[node]:
                    if nxt not in visited:
                        visited.add(nxt)
                        stack.append((nxt, product * value))
            return -1.0                     # no path, the two are not linked

        return [divide(a, b) for a, b in queries]

solution = Solution()
print(solution.calcEquation([["a","b"],["b","c"]], [2.0,3.0],
                            [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]))   # Output: [6.0, 0.5, -1.0, 1.0, -1.0]
print(solution.calcEquation([["a","b"],["b","c"],["bc","cd"]], [1.5,2.5,5.0],
                            [["a","c"],["c","b"],["bc","cd"],["cd","bc"]]))         # Output: [3.75, 0.4, 5.0, 0.2]
print(solution.calcEquation([["a","b"]], [0.5],
                            [["a","b"],["b","a"],["a","c"],["x","y"]]))             # Output: [0.5, 2.0, -1.0, -1.0]
