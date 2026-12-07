from collections import defaultdict
class Solution:
    def validArrangement(self, pairs):
        graph = defaultdict(list)
        inOutDeg = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            inOutDeg[start] += 1
            inOutDeg[end] -= 1

        startNode = pairs[0][0]

        for node in inOutDeg:
            if inOutDeg[node] == 1:
                startNode = node
                break

        path = []

        def dfs(curr):
            while graph[curr]:
                nextNode = graph[curr].pop()
                dfs(nextNode)
                path.append([curr, nextNode])

        dfs(startNode)

        return path[::-1]
