import heapq

graph = {
    1: [(1, 2), (2, 3), (4, 4)],
    2: [(1, 1), (3, 5), (2, 7)],
    3: [(2, 1), (5, 6), (3, 5)],
    4: [(4, 1), (2, 6), (3, 7)],
    5: [(3, 2), (7, 3), (4, 8), (6, 9)],
    6: [(5, 3), (2, 4), (7,8), (3, 10)],
    7: [(2, 2), (3, 4), (5, 9), (7, 10)],
    8: [(4, 5), (7, 6), (4, 11)],
    9: [(6, 5), (5, 7), (1, 11)],
    10: [(3, 6), (7, 7), (4, 11)],
    11: [(4, 8), (1, 9), (4, 10)]
}

def prim_algoritm(graph, start=1):
    mst = []                # Тут  зберігаю ребра мінімального остова
    global total_weight
    total_weight=0
    visited = set([start])  # Починаю з першої вершини потім буду додавати до множини інші вершини
    V = graph[start][:] # Додаю всі ребра від стартової вершини 
    heapq.heapify(V)    # Перетворю список ребер на мін-купу по вазі(запамятати цей метод!!!)

    while V:
        weight, next_V = heapq.heappop(V)  # Беру ребро з найменшою вагою і видаляю його з "V"
        if next_V not in visited:              # Якщо вершина ще не додана в MST
            visited.add(next_V)                
            mst.append((weight, next_V))     
            total_weight+=weight

            # Додаю всі нові ребра від цієї вершини для наступних перевірок
            for neighbor_vertex_to_next_V in graph[next_V]:
                if neighbor_vertex_to_next_V[1] not in visited:
                    heapq.heappush(V, neighbor_vertex_to_next_V) 
    return mst 

mst = prim_algoritm(graph)
print("Мінімальне остове дерево (вага, вершина):")
k=1
for edge in mst:
    print("Крок ", k, ": ","додав")
    print(edge)
    k+=1
print("Початкова вершина 1 MST: (вага, вершина) ",mst)
print("Сумарна вага дерева: ", total_weight)
