class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj_list = [[] for i in range(n+1)]
        for source, target, time in times:
            adj_list[source].append([target, time])
        pq = []
        dist = [float("inf")] * (n+1)
        dist[k] = 0
        visited = set()
        max_time = 0
        heapq.heappush(pq, (0, k))
        while (len(pq)):
            curr = heapq.heappop(pq)
            curr_node = curr[1]
            curr_val = curr[0]
            if curr_node in visited:
                continue
            visited.add(curr_node)
            for node, time in adj_list[curr_node]:
                if (curr_val + time < dist[node]):
                    dist[node] = curr_val + time
                    heapq.heappush(pq, (curr_val + time, node))
        if (len(visited) == n):
            return max(dist[1:])
        else:
            return -1
        



        

        

        