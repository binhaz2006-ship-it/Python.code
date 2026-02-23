import heapq
def prim(graph):
    num_nodes = len(graph)
    if num_nodes == 0:
        return []
    start_node = list(graph.keys())[0] 
    visited = {start_node}
    min_heap = [] 
    for weight, neighbor in graph[start_node]:
        heapq.heappush(min_heap, (weight, start_node, neighbor))
    mst_edges = []
    total_weight = 0
    while len(mst_edges) < num_nodes - 1 and min_heap:
        
        weight, u, v = heapq.heappop(min_heap)
        if v in visited:
            continue
        visited.add(v)
        mst_edges.append((u, v, weight))
        total_weight += weight     
        if v in graph:
            for next_weight, neighbor in graph[v]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (next_weight, v, neighbor))
    if len(visited) == num_nodes:
        return mst_edges, total_weight
    else:
        print("Đồ thị không liên thông, không tìm được MST bao trùm tất cả các đỉnh.")
        return [], 0 
graph_example = {
    0: [(4, 1), (4, 2), (5, 3)], 
    1: [(4, 0), (2, 2)],
    2: [(4, 0), (2, 1)],
    3: [(5, 0)]
}

mst_edges, total_weight = prim(graph_example)

print(f"Cạnh MST (Prim): {mst_edges}")
print(f"Tổng trọng số MST: {total_weight}")

if total_weight > 0:
    print("\n✅ Thuật toán Prim chạy thành công!")
else:
    print("\n❌ Có lỗi xảy ra hoặc đồ thị không liên thông.")