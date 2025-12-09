#Program implementing Depth First Search (DFS) algorithm using adjacency list representation

class Graph:
    def __init__(self):
        self.graph = {} 

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)

    def dfs_util(self, v, visited):
        visited.add(v)
        print(v, end=' ')

        for neighbor in self.graph.get(v, []):
            if neighbor not in visited:
                self.dfs_util(neighbor, visited)

    def dfs(self, start_vertex):
        visited = set()
        self.dfs_util(start_vertex, visited)

if __name__ == "__main__":
    n = int(input("Enter number of edges: "))
    g = Graph()
    print("Enter edges (u v) one per line:")
    for _ in range(n):
        u, v = map(int, input().split())
        g.add_edge(u, v)
    g.dfs(0)