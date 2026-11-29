class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        
        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
            
        ans = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            if root_u == root_v:
                ans.append(True)
                continue
                
            valid = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    valid = False
                    break
                    
            if valid:
                parent[root_u] = root_v
            ans.append(valid)
            
        return ans