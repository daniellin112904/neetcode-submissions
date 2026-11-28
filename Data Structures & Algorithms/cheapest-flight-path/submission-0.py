"""
Input: 
-int n: # of nodes
-flights: list of lists where every list contains: start node, target node, time it takes to get from start to target
-node src: start
-node dst: target
int k: # of stops given
Output: int: minimum within k stops
Method: dijkstra, but revisit nodes with shorter steps
Plan:
-minheap: (cost, node, stops)
-while minheap (sorted by k):
    -take node, add values to map
    -add neighbors to heap
    -if node already in heap:
        -take path with least cost
    -if stops > k:
        -check map to see if there is another path with lower stops
        -break

-return min of eligible node in dict
"""

"""
(cost, node, stops), k=2
heap: (700, 3, 2), (400, 3, 3)
current = (200, 2, 2)
neighbor = 3
map {0: (0,0), 3: (700, 2)}
result [700, ]
"""

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = defaultdict(list)
        for start, target, cost in flights:
            adj[start].append((target, cost))

        min_heap = [(0, src, 0)] # cost, node, stops
        min_cost = {}

        while min_heap:
            cost, node, stops = heapq.heappop(min_heap)

            if node == dst:
                return cost

            if stops > k:
                continue
            
            for neighbor, price in adj[node]:
                new_cost = cost + price
                new_stops =  stops + 1

                if (neighbor, new_stops) not in min_cost or new_cost < min_cost[(neighbor, new_stops)]:
                    min_cost[(neighbor, new_stops)] = new_cost
                    heapq.heappush(min_heap, (new_cost, neighbor, new_stops))

        return -1