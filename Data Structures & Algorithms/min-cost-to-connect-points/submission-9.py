class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        adj_list = [[] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if (i == j):
                    continue
                cost = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                adj_list[i].append((cost, j))
        pq = []
        ret = 0
        dist = [float("inf")] * n
        heapq.heappush(pq, (0,0))
        visited = set()
        while (len(pq)):
            curr = heapq.heappop(pq)
            currNode = curr[1]
            #print(curr)
            if currNode in visited:
                continue
            visited.add(currNode)
            currDist = curr[0]
            ret += currDist
            for cost, node in adj_list[currNode]:
                if (cost < dist[node]):
                    dist[node] = cost
                    heapq.heappush(pq, (cost, node))
        return ret
                    
            
            

        

        