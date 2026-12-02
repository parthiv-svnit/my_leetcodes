class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(s)
        g = [[] for _ in range(n)]
        for i in range(1, n):
            g[parent[i]].append(i)
        out = [0] * n
        d = defaultdict(list)
        def dfs(i: int, fa: int):
            out[i] = 1
            idx = s[i]
            k = fa
            if len(d[idx]) > 0:
                k = d[idx][-1]
            d[idx].append(i)
            
            for j in g[i]:
                dfs(j, i)
            d[idx].pop()
            if k != -1:
                out[k] += out[i]

        dfs(0, -1)
        return out