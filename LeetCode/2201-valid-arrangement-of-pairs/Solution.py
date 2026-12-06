from collections import defaultdict

class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        diff = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            diff[u] += 1
            diff[v] -= 1

        start = pairs[0][0]
        for node, d in diff.items():
            if d == 1:
                start = node
                break

        stack = [start]
        order = []

        while stack:
            while graph[stack[-1]]:
                stack.append(graph[stack[-1]].pop())
            order.append(stack.pop())

        order.reverse()
        return [[order[i], order[i + 1]] for i in range(len(order) - 1)]