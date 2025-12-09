#Code implementing Breadth-First Search (BFS) algorithm in Python using adjacency list representation

from collections import deque
class Graph:
    def __init__(self):
        self.graph = {}  # Dictionary to store the adjacency list

    def add_edge(self, u, v):
        if u not in self.graph:
            self.graph[u] = []
        self.graph[u].append(v)

    def bfs(self, start_vertex):
        visited = set()  # Set to keep track of visited nodes
        queue = deque([start_vertex])  # Initialize a queue for BFS
        visited.add(start_vertex)

        while queue:
            vertex = queue.popleft()
            print(vertex, end=' ')

            for neighbor in self.graph.get(vertex, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

if __name__ == "__main__":
    n = int(input("Enter number of edges: "))
    g = Graph()
    print("Enter edges (u v) one per line:")
    for _ in range(n):
        u, v = map(int, input().split())
        g.add_edge(u, v)
    g.bfs(0)