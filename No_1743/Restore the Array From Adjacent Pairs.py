class Solution:
    def restoreArray(self, adjacentPairs: list[list[int]]) -> list[int]:
        n = len(adjacentPairs) + 1
        counter = DefaultDict(int)
        graph = DefaultDict(set)
        for e1, e2 in adjacentPairs:
            counter[e1] += 1
            counter[e2] += 1
            graph[e1].add(e2)
            graph[e2].add(e1)

        first = 0
        for e, c in counter.items():
            if c == 1:
                first = e

        ans = [first]
        while len(ans) != n:
            pre = ans[-1]
            for e in graph[pre]:
                ans.append(e)
                graph[e].remove(pre)

        return ans