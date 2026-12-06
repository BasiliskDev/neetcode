class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj_list = [[] for _ in range(n)]
        for [f, t, price] in flights:
            adj_list[f].append((price, t))
        pq = [(0, src, -1)]
        minPrices = [[float("inf")] * (k+1) for _ in range(n)]
        while (len(pq)):
            #print(pq)
            price, currNode, stops = heapq.heappop(pq)
            if (currNode == dst and stops <= k):
                return price
            if (stops >= k):
                continue
            for p, t in adj_list[currNode]:
                if (minPrices[t][stops+1] > price+p):
                    minPrices[t][stops+1] = price+p
                    heapq.heappush(pq, (price+p, t, stops+1))
        return -1
        