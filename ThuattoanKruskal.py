class UF:
    def Union(union,n):
        union.parent = [ i for i in range(n)]
        union.rank = [0]*n
    def Find( find,n):
        if n == find.parent [n]:
            return n
        else: 
            find.parent[n]=find.Find(find.parent[n])  
            return find.parent[n]
    def union(self, u, v):
        root_u = self.Find(u)
        root_v = self.Find(v)
        if root_u == root_v:
            return False 
        if self.rank[root_u] < self.rank[root_v]:
            self.parent[root_u] = root_v
        elif self.rank[root_u] > self.rank[root_v]:
            self.parent[root_v] = root_u
        else:
            self.parent[root_v] = root_u
            self.rank[root_u] += 1
        return True
def kruskal(n, edges):
    edges.sort(key=lambda x: x[2])
    uf = UF()
    uf.Union(n)
    mst = []
    total_weight = 0
    for u, v, w in edges:
        if uf.union(u, v):
            mst.append((u, v, w))
            total_weight += w
    return mst, total_weight
edges = [
    (0, 1, 4),
    (0, 2, 4),
    (1, 2, 2),
    (0, 3, 5)
]
mst, total = kruskal(4, edges)
print("MST edges:", mst)
print("Total weight:", total)
