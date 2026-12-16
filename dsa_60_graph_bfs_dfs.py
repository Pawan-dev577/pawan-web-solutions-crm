from collections import deque

# Graph banate hain (Adjacency List)
#   0 --- 1
#   |     | \
#   |     |  4
#   |     | /
#   2 --- 3

graph = {
    0: [1, 2],
    1: [0, 3, 4],
    2: [0, 3],
    3: [1, 2, 4],
    4: [1, 3]
}

# 1. Graph BFS (Level-by-level / Shortest path logic)
def graph_bfs(graph, start):
    visited = set([start])   # Shuruati node ko visited mark karo
    queue = deque([start])   # Line (Queue) mein daalo
    result = []

    while queue:
        node = queue.popleft()
        result.append(node)

        # Is node ke saare padosiyon ko check karo
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    return result

# 2. Graph DFS (Gehrai mein jaane wala logic)
def graph_dfs(graph, start):
    visited = set()
    result = []

    def dfs(node):
        visited.add(node)
        result.append(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                dfs(neighbor)

    dfs(start)
    return result

print("Graph BFS starting from 0:", graph_bfs(graph, 0))  # Expected: [0, 1, 2, 3, 4]
print("Graph DFS starting from 0:", graph_dfs(graph, 0))  # Expected: [0, 1, 3, 2, 4]