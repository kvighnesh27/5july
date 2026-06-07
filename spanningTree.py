class DisjointSet:
    def __init__(self, vertices):
        # Initially, each vertex is its own parent (its own separate set)
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}

    def find(self, item):
        # Find the "root" of the set this item belongs to
        if self.parent[item] == item:
            return item
        # Path compression: flattens the tree to speed up future lookups
        self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, set1, set2):
        root1 = self.find(set1)
        root2 = self.find(set2)

        # If they have different roots, they are not connected yet. We can connect them.
        if root1 != root2:
            # Attach the smaller tree under the taller tree (Union by Rank)
            if self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            elif self.rank[root1] < self.rank[root2]:
                self.parent[root1] = root2
            else:
                self.parent[root2] = root1
                self.rank[root1] += 1
            return True # Successfully connected
        
        return False # They were already connected (adding an edge would create a cycle)

def find_minimum_spanning_tree(vertices, edges):
    # 1. Sort all edges from lowest cost to highest cost
    edges.sort(key=lambda x: x[2])
    
    ds = DisjointSet(vertices)
    mst_edges = []
    total_minimum_cost = 0
    
    # 2. Iterate through the sorted edges
    for u, v, weight in edges:
        # 3. If connecting these two vertices doesn't create a cycle, add to MST
        if ds.union(u, v):
            mst_edges.append((u, v, weight))
            total_minimum_cost += weight
            
            # Optimization: If we have connected all vertices (V-1 edges), we can stop early
            if len(mst_edges) == len(vertices) - 1:
                break
                
    return total_minimum_cost, mst_edges

# --- Test Case ---
# Format: (City A, City B, Cost)
vertices = ['A', 'B', 'C', 'D', 'E']
edges = [
    ('A', 'B', 4), ('A', 'C', 2),
    ('B', 'C', 1), ('B', 'D', 5),
    ('C', 'D', 8), ('C', 'E', 10),
    ('D', 'E', 2), ('D', 'A', 6)
]

min_cost, resulting_tree = find_minimum_spanning_tree(vertices, edges)

print(f"Total Minimum Cost: {min_cost}")
print("Edges used in the Minimum Spanning Tree:")
for u, v, weight in resulting_tree:
    print(f"{u} -- {v} (Cost: {weight})")