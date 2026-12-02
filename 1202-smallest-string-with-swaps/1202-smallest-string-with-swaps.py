class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        
        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
            
        for u, v in pairs:
            root_u, root_v = find(u), find(v)
            if root_u != root_v:
                parent[root_u] = root_v
                
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
            
        res = list(s)
        for indices in groups.values():
            chars = sorted(res[i] for i in indices)
            for i, c in zip(indices, chars):
                res[i] = c
                
        return "".join(res)