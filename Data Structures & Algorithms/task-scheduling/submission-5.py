class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = Counter(tasks)
        heap = []
        q = deque()

        for v in counter.values():
            heapq.heappush(heap, -v)
        
        cycle = 0
        while heap or q:
            cycle += 1
            if heap:
                count = heapq.heappop(heap) + 1
                if count != 0:
                    q.append([count, cycle + n])
            else:
                cycle = q[0][1]
            
            if q and q[0][1] == cycle:
                heapq.heappush(heap, q.popleft()[0])

        return cycle        