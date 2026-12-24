class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adjList = defaultdict(list)

        for u, v, w in flights:
            adjList[u].append((v, w))

        heap = [(0, 0, src)]
        visited = {}
        while heap:
            cost, stops, airport = heapq.heappop(heap)
            if airport == dst:
                return cost
            
            if stops == k + 1:
                continue
            
            if airport in visited and visited[airport] <= stops:
                continue
            visited[airport] = stops

            for (v, w) in adjList[airport]:
                heapq.heappush(heap, (cost + w, stops + 1, v))

        return -1 