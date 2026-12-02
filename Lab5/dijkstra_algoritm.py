import heapq

inf = float('inf')
start = 1

def dijkstra_algorithm():
    distances = {v: inf for v in graph}
    distances[start] = 0
    visited = set()
    not_visited_v = ([(0, start)] )  # (вага ребра, вершина)
    while not_visited_v :
        weight, next_V = heapq.heappop(not_visited_v)
        if next_V in visited:
            continue
        visited.add(next_V)
        for edge in graph[next_V]:
            edge_weight, to_vertex = edge
            if to_vertex not in visited:
                new_distance = distances[next_V] + edge_weight
                if new_distance < distances[to_vertex]:
                    distances[to_vertex] = new_distance
                    heapq.heappush(not_visited_v, (new_distance, to_vertex))              
    return distances
        

        
graph={
    # вершина: [(вага ребра, вершина куди веде ребро), ...]
    start: [(6, 2), (3, 7)],
    2 : [(2,8),(7,3)],
    3 : [(1, 4),(3,9)],
    4 : [(1,10),(4, 5)],
    5 : [(7,11),(1,6)],
    6 : [(5,12)],
    7 : [(7,13),(8,8)],
    8 : [(3,14),(1,9)],
    9 : [(4, 15),(8, 10)],
    10 : [(5,16),(2,11)],
    11 : [(4,17),(1,12)],
    12 : [(7, 18)],
    13 : [(3,19),(1,14)],
    14 : [(2,20),(3,15)],
    15 : [(1,21),(3,16)],
    16 : [(3, 22),(4,17)],
    17 : [(4, 23),(2,18)],
    18 : [(5,24)],
    19 : [(1,25),(7,20)],
    20 : [(7,26),(1,21)],
    21 : [(3, 27),(5,22)],
    22 : [(8,28),(3,23)],
    23 : [(1,29),(8,24)],
    24 : [(7,30)],
    25 : [(4, 26)],
    26 : [(2, 27)],
    27 : [(3, 28)],
    28 : [(7, 29)],
    29 : [(6, 30)],
    30 : []
}
result = dijkstra_algorithm()
print("Відстань від вершини 1 до вершини 30:", result[30])

#print("Найкоротший шлях від вершини 1 до інших вершин: ")
#print(result)
