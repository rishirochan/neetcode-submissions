class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = Counter(tasks)
        maxheap = [-t for t in freq.values()]
        time = 0
        heapq.heapify(maxheap)
        q = deque([])

        while q or maxheap:
            if maxheap:
                val = heapq.heappop(maxheap) + 1
                if val:
                    q.append((val, n + time))
            if q and q[0][1] == time:
                heapq.heappush(maxheap, q.popleft()[0])
            time += 1
        
        return time