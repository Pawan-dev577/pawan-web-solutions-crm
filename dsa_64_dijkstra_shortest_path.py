import heapq

def dijkstra(graph, start):
    # Step 1: सभी नोड्स की शुरुआती दूरी infinity रखो, सिर्फ़ start की 0
    distances = {node: float('inf') for node in graph}
    distances[start] = 0

    # Min-Heap में (distance, node) रखेंगे ताकि सबसे छोटा रास्ता पहले निकले
    min_heap = [(0, start)]

    while min_heap:
        curr_dist, curr_node = heapq.heappop(min_heap)

        # अगर इससे छोटा रास्ता पहले ही मिल चुका है, तो आगे मत बढ़ो
        if curr_dist > distances[curr_node]:
            continue

        # सभी पड़ोसियों तक पहुँचने की नई दूरी चेक करो
        for neighbor, weight in graph[curr_node]:
            new_dist = curr_dist + weight

            # अगर नया रास्ता छोटा है, तो अपडेट करो और हीप में डालो
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(min_heap, (new_dist, neighbor))

    return distances

# Weighted Directed Graph: node -> [(neighbor, weight), ...]
#   0 --(4)--> 1
#   |          |
#  (1)        (1)
#   v          v
#   2 --(2)--> 3 --(5)--> 4
graph = {
    0: [(1, 4), (2, 1)],
    1: [(3, 1)],
    2: [(1, 2), (3, 5)],
    3: [(4, 3)],
    4: []
}

shortest_paths = dijkstra(graph, 0)
print("Shortest distances from Node 0:")
for node, dist in shortest_paths.items():
    print(f"  0 -> {node} : {dist}")